import React from "react";
import { Composition } from "remotion";
import { Shot } from "./Shot";
import { DURATION } from "./direction";
export const Root: React.FC = () => (<>
  <Composition id="GrayFilm" component={Shot} defaultProps={{ gray: true, audio: false }} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  <Composition id="Windmill" component={Shot} defaultProps={{ gray: false, audio: false }} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
</>);
