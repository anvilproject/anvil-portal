import { render, screen } from "@testing-library/react";
import { Datasets } from "../components/Releases/components/Card/components/Datasets/datasets";

const DATASETS = ["AnVIL_CMH_GAFK_WGS", "AnVIL_CMH_GAFK_ES"];

describe("release card datasets", () => {
  it("shows each affected dataset as a filled chip, as NTagChip draws it", () => {
    render(<Datasets datasetsAffected={DATASETS} />);
    for (const dataset of DATASETS) {
      expect(screen.getByText(dataset).closest(".MuiChip-root")).toHaveClass(
        "MuiChip-filled"
      );
    }
  });

  it("renders nothing when no datasets are affected", () => {
    const { container } = render(<Datasets datasetsAffected={[]} />);
    expect(container).toBeEmptyDOMElement();
  });
});
