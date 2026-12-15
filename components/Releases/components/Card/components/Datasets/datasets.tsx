import { NTagChip } from "@databiosphere/findable-ui/lib/contracts/cc/NTagChip/nTagChip";
import { STACK_PROPS } from "@databiosphere/findable-ui/lib/styles/common/mui/stack";
import type { JSX } from "react";
import { StyledStack } from "./datasets.styles";
import type { Props } from "./types";

export const Datasets = ({ datasetsAffected }: Props): JSX.Element | null => {
  if (!datasetsAffected || datasetsAffected.length === 0) return null;
  return (
    <StyledStack
      direction={STACK_PROPS.DIRECTION.ROW}
      spacing={1}
      sx={{ flexWrap: STACK_PROPS.FLEX_WRAP.WRAP }}
      useFlexGap
    >
      {datasetsAffected.map((dataset) => (
        <NTagChip key={dataset} label={dataset} />
      ))}
    </StyledStack>
  );
};
