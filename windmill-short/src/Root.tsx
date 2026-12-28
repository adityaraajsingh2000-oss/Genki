import React from "react";
import { Composition } from "remotion";
import { Shot } from "./Shot";
import { BOY, DURATION } from "./cues";
const size = { fps: 30, width: 1080, height: 1920 };
export const Root: React.FC = () => (<>
  <Composition id="BoyGray" component={Shot} defaultProps={{ gray: true, audio: false, story: "boy" as const }} durationInFrames={BOY.DURATION} {...size} />
  <Composition id="BoyColor" component={Shot} defaultProps={{ gray: false, audio: false, story: "boy" as const }} durationInFrames={BOY.DURATION} {...size} />
  <Composition id="GrayFilm" component={Shot} defaultProps={{ gray: true, audio: false, story: "grandpa" as const }} durationInFrames={DURATION} {...size} />
  <Composition id="Windmill" component={Shot} defaultProps={{ gray: false, audio: false, story: "grandpa" as const }} durationInFrames={DURATION} {...size} />
</>);
