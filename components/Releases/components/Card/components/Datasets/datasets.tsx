import { NTagChip } from "@databiosphere/findable-ui/lib/contracts/cc/NTagChip/nTagChip";
import type { JSX } from "react";
import { StyledStack } from "./datasets.styles";
import type { Props } from "./types";

export const Datasets = ({ datasetsAffected }: Props): JSX.Element | null => {
  if (!datasetsAffected || datasetsAffected.length === 0) return null;
  return (
    <StyledStack direction="row" flexWrap="wrap" gap={1} useFlexGap>
      {datasetsAffected.map((dataset) => (
        <NTagChip key={dataset} label={dataset} />
      ))}
    </StyledStack>
  );
};
