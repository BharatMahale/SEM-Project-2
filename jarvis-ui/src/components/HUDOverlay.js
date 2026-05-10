import React from "react";
import "./HUD.css";

export default function HUDOverlay({ thinking }) {
  return (
    <div className="hud-overlay">

      {/* LEFT PANEL */}
      <div className="hud-left">
        <h4>SYSTEM STATUS</h4>
        <div>ENERGY <span>90%</span></div>
        <div>INTEGRITY <span>97%</span></div>
        <div>AI LOAD <span>{thinking ? "78%" : "35%"}</span></div>
        <div>NEURAL <span>84%</span></div>
      </div>

      {/* RIGHT PANEL */}
      <div className="hud-right">
        <h4>CORE TEMP</h4>
        <div className="temp">{thinking ? "58°C" : "42°C"}</div>
      </div>

      {/* BOTTOM STATUS */}
      {thinking && (
        <div className="hud-processing">
          PROCESSING...
        </div>
      )}

    </div>
  );
}