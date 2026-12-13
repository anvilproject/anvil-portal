import { Stack } from "@mui/material";
import { JSX } from "react";
import { CARDS as WORKSPACES } from "../../../Home/components/Section/components/SectionWorkspaces/common/content";
import { Card } from "../../../Home/components/Section/components/SectionWorkspaces/components/Workspaces/components/Card/card";

export const Workspaces = (): JSX.Element => {
  return (
    <Stack sx={{ gap: 4, my: 6 }}>
      {WORKSPACES.map((card, index) => (
        <Card key={index} card={card} />
      ))}
    </Stack>
  );
};
