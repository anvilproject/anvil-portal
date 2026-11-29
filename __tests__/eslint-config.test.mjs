/**
 * @jest-environment node
 */
import { beforeAll, describe, expect, it } from "@jest/globals";
import { spawnSync } from "child_process";
import path from "path";
import { fileURLToPath } from "url";

// CI does not run `npm run lint`, so `npm test` checks the eslint-plugin-sonarjs rules the config names

const ROOT_DIR = fileURLToPath(new URL("..", import.meta.url));
const ESLINT_BIN = path.join(ROOT_DIR, "node_modules/eslint/bin/eslint.js");
const LINT_TIMEOUT_MS = 120000;

// A virtual path inside the repo, so the repo's config applies to stdin.
const STDIN_FILENAME = path.join(ROOT_DIR, "components/eslintConfigFixture.ts");

// Files whose eslint-disable comments name eslint-plugin-sonarjs rules.
const FILES_WITH_SONARJS_DIRECTIVES = [
  "docs/common/utils.ts",
  "scripts/fetch-citations.mjs",
];

/**
 * Runs the ESLint CLI with the repo's config and returns its JSON results.
 * @param args - Arguments for the ESLint CLI.
 * @param input - Text to lint from stdin, if any.
 * @returns ESLint's results, one per linted file.
 */
function runEslint(args, input) {
  const result = spawnSync(
    process.execPath,
    [ESLINT_BIN, "--format", "json", ...args],
    {
      cwd: ROOT_DIR,
      encoding: "utf8",
      input,
      maxBuffer: 64 * 1024 * 1024,
      timeout: LINT_TIMEOUT_MS,
    }
  );
  if (result.error) throw result.error;
  // ESLint exits 0 when clean and 1 when it reports errors; anything else means it did not run.
  if (result.status !== 0 && result.status !== 1)
    throw new Error(
      `ESLint failed (status ${result.status}, signal ${result.signal}): ${result.stderr}`
    );
  return JSON.parse(result.stdout);
}

/**
 * Builds a function whose sonarjs cognitive complexity is the given number.
 * @param name - Function name.
 * @param complexity - Number of `if` statements.
 * @returns Source of the function.
 */
function functionWithComplexity(name, complexity) {
  const ifs = Array.from(
    { length: complexity },
    (_, i) => `  if (n === ${i}) total += ${i};`
  ).join("\n");
  return `export function ${name}(n: number): number {\n  let total = 0;\n${ifs}\n  return total;\n}\n`;
}

const FIXTURE = [
  functionWithComplexity("atThreshold", 15),
  functionWithComplexity("overThreshold", 16),
  "// TODO replace this placeholder\n",
  'export const DATA_URL = "http://data.anvilproject.org/catalog.json";\n',
].join("\n");

/**
 * Returns the 1-based line where the given text first appears in the fixture.
 * @param text - Text to find.
 * @returns Line number.
 */
function fixtureLine(text) {
  return FIXTURE.split("\n").findIndex((line) => line.includes(text)) + 1;
}

describe("eslint.config.mjs with eslint-plugin-sonarjs", () => {
  let stdinResult;

  beforeAll(() => {
    [stdinResult] = runEslint(
      ["--stdin", "--stdin-filename", STDIN_FILENAME],
      FIXTURE
    );
  }, LINT_TIMEOUT_MS);

  const messagesFor = (ruleId) =>
    stdinResult.messages.filter((message) => message.ruleId === ruleId);

  it("loads without a fatal error", () => {
    expect(stdinResult.messages.filter((m) => m.fatal)).toEqual([]);
  });

  it("reports cognitive complexity above 15 as an error, and 15 not at all", () => {
    const issues = messagesFor("sonarjs/cognitive-complexity");
    expect(issues.map(({ line, severity }) => ({ line, severity }))).toEqual([
      { line: fixtureLine("function overThreshold"), severity: 2 },
    ]);
  });

  it("reports a TODO comment as a warning", () => {
    const issues = messagesFor("sonarjs/todo-tag");
    expect(issues.map(({ line, severity }) => ({ line, severity }))).toEqual([
      { line: fixtureLine("// TODO"), severity: 1 },
    ]);
  });

  it("applies the recommended preset's sonarjs/no-clear-text-protocols", () => {
    const issues = messagesFor("sonarjs/no-clear-text-protocols");
    expect(issues.map(({ line, severity }) => ({ line, severity }))).toEqual([
      { line: fixtureLine("DATA_URL"), severity: 2 },
    ]);
  });

  it(
    "finds every sonarjs rule that an eslint-disable comment names, and uses each comment",
    () => {
      const results = runEslint(FILES_WITH_SONARJS_DIRECTIVES);
      const problems = results.flatMap(({ filePath, messages }) =>
        messages
          .filter(
            ({ message }) =>
              /Definition for rule .* was not found/.test(message) ||
              /Unused eslint-disable directive/.test(message)
          )
          .map(({ line, message }) => ({
            file: path.relative(ROOT_DIR, filePath),
            line,
            message,
          }))
      );
      expect(results).toHaveLength(FILES_WITH_SONARJS_DIRECTIVES.length);
      expect(problems).toEqual([]);
    },
    LINT_TIMEOUT_MS
  );
});
