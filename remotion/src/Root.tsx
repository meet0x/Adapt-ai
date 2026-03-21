import { Composition } from "remotion";
import { AdaptAIDemo } from "./Demo";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="AdaptAIDemo"
        component={AdaptAIDemo}
        durationInFrames={450}   // 15 seconds at 30fps
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
