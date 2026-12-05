/**
 * @jest-environment node
 */
import { afterEach, beforeEach, describe, expect, it } from "@jest/globals";
import { spawnSync } from "child_process";
import { promises as fsp } from "fs";
import os from "os";
import path from "path";
import { fileURLToPath } from "url";

// Each test runs a conversion script in a temporary copy of the folders it reads and writes

const ROOT = fileURLToPath(new URL("..", import.meta.url));
const NODE_MODULES = path.join(ROOT, "node_modules");

const CSER_SCRIPT = "scripts/convert-cser-publications.mjs";
const CSER_CSV =
  "scripts/files/CSER Publications PubMed CSV Save As - 20230523.csv";
const CSER_JSON =
  "components/Consortia/CSER/components/Publications/publications.json";

const GREGOR_SCRIPT = "scripts/convert-gregor-publications.ts";
const GREGOR_CSV = "scripts/files/gregor_publications_pmid_doi.csv";
const GREGOR_JSON =
  "components/Consortia/GREGoR/components/Publications/publications.json";

const CSER_TIMEOUT_MS = 30000;
const GREGOR_TIMEOUT_MS = 60000;

// Stands in for got, so the GREGoR script makes no network request: each Crossref work's title is its DOI
const GOT_STUB = `export default async function got(url) {
  const doi = decodeURIComponent(url.split("/works/")[1]);
  return { body: JSON.stringify({ message: { title: [doi] } }) };
}
`;

let dir;

beforeEach(async () => {
  dir = await fsp.mkdtemp(path.join(os.tmpdir(), "publication-csv-"));
});

afterEach(async () => {
  await fsp.rm(dir, { force: true, recursive: true });
});

/**
 * Copies a file from the repo to the same relative path in the temporary folder.
 * @param relativePath - Path relative to the repo root.
 */
async function copyFromRepo(relativePath) {
  const target = path.join(dir, relativePath);
  await fsp.mkdir(path.dirname(target), { recursive: true });
  await fsp.copyFile(path.join(ROOT, relativePath), target);
}

/**
 * Links a package from the repo's node_modules into the temporary folder's node_modules.
 * @param name - Package name.
 */
async function linkPackage(name) {
  await fsp.mkdir(path.join(dir, "node_modules"), { recursive: true });
  await fsp.symlink(
    path.join(NODE_MODULES, name),
    path.join(dir, "node_modules", name)
  );
}

/**
 * Reads a JSON file from the temporary folder.
 * @param relativePath - Path relative to the temporary folder.
 * @returns parsed JSON.
 */
async function readOutputJson(relativePath) {
  return JSON.parse(await fsp.readFile(path.join(dir, relativePath), "utf8"));
}

describe("convert-cser-publications", () => {
  it(
    "converts the CSER CSV to the committed publications JSON",
    async () => {
      await copyFromRepo(CSER_SCRIPT);
      await copyFromRepo(CSER_CSV);
      await fsp.mkdir(path.join(dir, path.dirname(CSER_JSON)), {
        recursive: true,
      });
      await linkPackage("csv-parse");

      const { status, stderr } = spawnSync(
        process.execPath,
        [path.basename(CSER_SCRIPT)],
        {
          cwd: path.join(dir, "scripts"),
          encoding: "utf8",
          timeout: CSER_TIMEOUT_MS,
        }
      );

      // Shows stderr when the script fails, without failing on warnings.
      expect({ status, stderr }).toMatchObject({ status: 0 });
      const committed = JSON.parse(
        await fsp.readFile(path.join(ROOT, CSER_JSON), "utf8")
      );
      expect(await readOutputJson(CSER_JSON)).toEqual(committed);
    },
    CSER_TIMEOUT_MS
  );
});

describe("convert-gregor-publications", () => {
  it(
    "requests a work for each CSV row with a DOI, keeping its PMID",
    async () => {
      await copyFromRepo(GREGOR_SCRIPT);
      await copyFromRepo(GREGOR_CSV);
      await fsp.mkdir(path.join(dir, path.dirname(GREGOR_JSON)), {
        recursive: true,
      });
      await linkPackage("csv-parse");
      await linkPackage("string-strip-html");
      await fsp.mkdir(path.join(dir, "node_modules/got"));
      await fsp.writeFile(
        path.join(dir, "node_modules/got/package.json"),
        JSON.stringify({ exports: "./index.js", name: "got", type: "module" })
      );
      await fsp.writeFile(
        path.join(dir, "node_modules/got/index.js"),
        GOT_STUB
      );

      const { status, stderr, stdout } = spawnSync(
        path.join(NODE_MODULES, ".bin/tsx"),
        [GREGOR_SCRIPT],
        { cwd: dir, encoding: "utf8", timeout: GREGOR_TIMEOUT_MS }
      );

      expect({ status, stderr }).toMatchObject({ status: 0 });
      // The CSV is simple enough to split by hand: two unquoted fields per line, CRLF line endings
      const [header, ...lines] = (
        await fsp.readFile(path.join(ROOT, GREGOR_CSV), "utf8")
      )
        .trim()
        .split(/\r?\n/);
      expect(header).toBe("PMID,DOI");
      const rows = lines.map((line) => {
        const [pmid, doi] = line.split(",");
        return { doi, pmid };
      });
      const rowsWithDoi = rows.filter(({ doi }) => doi);
      expect(rowsWithDoi.length).toBeGreaterThan(100);
      expect(await readOutputJson(GREGOR_JSON)).toEqual(
        rowsWithDoi.map(({ doi, pmid }) => ({
          authors: "",
          doi,
          journalOrBook: "",
          pmid,
          publicationYear: "",
          title: doi,
        }))
      );
      for (const { pmid } of rows.filter(({ doi }) => !doi)) {
        expect(stdout).toContain(`Missing DOI (PMID: ${pmid})`);
      }
    },
    GREGOR_TIMEOUT_MS
  );
});
