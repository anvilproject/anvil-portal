/**
 * @jest-environment node
 */
import { OutlineItem } from "@databiosphere/findable-ui/lib/components/Layout/components/Outline/types";
import matter from "gray-matter";
import { GetStaticPropsContext } from "next";
import { ParsedUrlQuery } from "querystring";
import * as docsUtils from "../docs/common/utils";
import { getStaticProps } from "../pages/news/[year]/[month]/[date]/[slug]";

jest.mock("../docs/common/utils", () => {
  const actual = jest.requireActual("../docs/common/utils");
  return {
    ...actual,
    extractMDXFrontmatter: jest.fn(actual.extractMDXFrontmatter),
  };
});

const OPTED_OUT_POST = [
  "---",
  'title: "Title"',
  'description: "Description"',
  'date: "2026-12-15"',
  "enableOutline: false",
  "---",
  "## Data",
  "### New data",
].join("\n");

const NEWSLETTER_PARAMS: NewsArticleParams = {
  date: "15",
  month: "12",
  slug: "anvil-newsletter-december-2026",
  year: "2026",
};

interface NewsArticleParams extends ParsedUrlQuery {
  date: string;
  month: string;
  slug: string;
  year: string;
}

/**
 * Returns the outline prop the news article page builds for the given post.
 * @param params - News article URL parameters.
 * @returns outline items.
 */
async function getOutline(params: NewsArticleParams): Promise<OutlineItem[]> {
  const result = await getStaticProps({ params } as GetStaticPropsContext);
  if (!("props" in result)) throw new Error("Expected page props");
  return (result.props as { outline: OutlineItem[] }).outline;
}

describe("news article outline", () => {
  it("lists the second- and third-level headings of a post that has them", async () => {
    const outline = await getOutline(NEWSLETTER_PARAMS);
    expect(outline[0]).toEqual({ depth: 2, hash: "data", value: "Data" });
    expect(outline.every(({ depth }) => depth === 2 || depth === 3)).toBe(true);
  });

  it("returns no outline for a post without those headings", async () => {
    const outline = await getOutline({
      date: "07",
      month: "12",
      slug: "mohd-version-1-data-release",
      year: "2026",
    });
    expect(outline).toEqual([]);
  });

  it("returns no outline for a post that sets enableOutline to false", async () => {
    jest
      .mocked(docsUtils.extractMDXFrontmatter)
      .mockReturnValueOnce(matter(OPTED_OUT_POST));
    expect(await getOutline(NEWSLETTER_PARAMS)).toEqual([]);
  });
});
