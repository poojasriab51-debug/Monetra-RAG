
import {
  forwardRef,
  useImperativeHandle,
  useRef
} from "react";

import { TalkingAvatarView } from "@interviewflowai/talking-avatar/react";

const Avatar = forwardRef(function Avatar(props, ref) {
  const avatarRef = useRef(null);

  useImperativeHandle(ref, () => ({
    speak: (audio) => avatarRef.current?.speak(audio),
    stopSpeaking: () => avatarRef.current?.stopSpeaking(),
    setStatus: (status) => avatarRef.current?.setStatus(status)
  }));

  return (
    <TalkingAvatarView
      ref={avatarRef}
      className="talking-avatar"
      style={{
        width: "100%",
        height: "100%"
      }}
      status="listening"
      onError={(error) => console.error("Avatar error:", error)}
    />
  );
});

export default Avatar;
