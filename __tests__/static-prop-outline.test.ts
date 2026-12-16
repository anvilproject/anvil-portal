/**
 * @jest-environment node
 */
import { OutlineItem } from "@databiosphere/findable-ui/lib/components/Layout/components/Outline/types";
import { Frontmatter } from "../content/entities";
import { getStaticPropOutline } from "../docs/common/utils";

const HEADINGS: OutlineItem[] = [
  { depth: 1, hash: "title", value: "Title" },
  { depth: 2, hash: "data", value: "Data" },
  { depth: 3, hash: "new-data", value: "New data" },
  { depth: 4, hash: "detail", value: "Detail" },
];

const FRONTMATTER_OUTLINE: OutlineItem[] = [
  { depth: 2, hash: "custom", value: "Custom" },
];

/**
 * Returns frontmatter with the given outline setting.
 * @param enableOutline - Whether the page shows its outline.
 * @returns frontmatter.
 */
function buildFrontmatter(enableOutline: boolean): Frontmatter {
  return { description: "Description", enableOutline, title: "Title" };
}

describe("getStaticPropOutline", () => {
  it("keeps second- and third-level headings when the outline is enabled", () => {
    expect(getStaticPropOutline(HEADINGS, buildFrontmatter(true))).toEqual([
      HEADINGS[1],
      HEADINGS[2],
    ]);
  });

  it("returns no outline when the outline is disabled", () => {
    expect(getStaticPropOutline(HEADINGS, buildFrontmatter(false))).toEqual([]);
  });

  it("uses the frontmatter outline in place of the headings", () => {
    const frontmatter = {
      ...buildFrontmatter(true),
      outline: FRONTMATTER_OUTLINE,
      overview: [],
    };
    expect(getStaticPropOutline(HEADINGS, frontmatter)).toEqual(
      FRONTMATTER_OUTLINE
    );
  });

  it("returns no outline when the page has no headings", () => {
    expect(getStaticPropOutline([], buildFrontmatter(true))).toEqual([]);
  });
});
