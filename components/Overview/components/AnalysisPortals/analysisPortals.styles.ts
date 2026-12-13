import { FONT } from "@databiosphere/findable-ui/lib/styles/common/constants/font";
import styled from "@emotion/styled";
import { Box } from "@mui/material";

export const Grid = styled(Box)`
  display: grid;

  .MuiPaper-root {
    .MuiCardActionArea-root {
      > div {
        justify-content: flex-start;
        padding: 16px;

        div:nth-of-type(1) {
          gap: 4px;
          grid-column: 2;

          h4 {
            font: ${FONT.BODY_500};
          }
        }

        div:nth-of-type(2) {
          grid-column: 1;
          grid-row: 1;
        }
      }
    }
  }
`;
