import { render, screen } from "@testing-library/react";
import { Datasets } from "../components/Releases/components/Card/components/Datasets/datasets";

const DATASETS = ["AnVIL_CMH_GAFK_WGS", "AnVIL_CMH_GAFK_ES"];

describe("release card datasets", () => {
  it("shows each affected dataset as an NTagChip, a filled chip with a white ring", () => {
    render(<Datasets datasetsAffected={DATASETS} />);
    for (const dataset of DATASETS) {
      const chip = screen.getByText(dataset).closest(".MuiChip-root");
      expect(chip).toHaveClass("MuiChip-filled");
      expect(chip).toHaveStyle({
        boxShadow: "0 0 0 2px var(--palette-common-white)",
      });
    }
  });

  it("renders nothing when no datasets are affected", () => {
    const { container } = render(<Datasets datasetsAffected={[]} />);
    expect(container).toBeEmptyDOMElement();
  });
});
