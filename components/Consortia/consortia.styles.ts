import styled from "@emotion/styled";
import { Box } from "@mui/material";

export const Consortia = styled(Box)`
  display: grid;

  .MuiCard-root {
    .MuiTypography-body-400-2lines {
      p {
        font: inherit;
        margin-bottom: 8px;

        &:last-of-type {
          margin: 0;
        }
      }
    }
  }
`;
