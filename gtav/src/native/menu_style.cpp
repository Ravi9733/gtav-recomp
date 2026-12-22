#include "menu_style.h"

#include <algorithm>

namespace gtav::native::menu_style {
namespace {
ImVec4 WithAlpha(ImVec4 c, float a) { c.w = a; return c; }
}

void LoadFont(ImGuiIO& io, float size_px) {
  ImFontConfig cfg;
  cfg.SizePixels = size_px;
  io.Fonts->AddFontDefault(&cfg);
}

void ApplyTheme(float scale, bool touch) {
  ImGui::StyleColorsDark();
  ImGuiStyle& s = ImGui::GetStyle();
  const ImVec4 accent(0.34f, 0.72f, 0.28f, 1.0f);
  ImVec4* c = s.Colors;
  c[ImGuiCol_WindowBg] = ImVec4(0.045f, 0.052f, 0.055f, 0.97f);
  c[ImGuiCol_FrameBg] = WithAlpha(ImVec4(1,1,1,1), 0.08f);
  c[ImGuiCol_FrameBgHovered] = WithAlpha(accent, 0.28f);
  c[ImGuiCol_FrameBgActive] = WithAlpha(accent, 0.42f);
  c[ImGuiCol_CheckMark] = accent;
  c[ImGuiCol_SliderGrab] = accent;
  c[ImGuiCol_SliderGrabActive] = accent;
  c[ImGuiCol_Button] = WithAlpha(accent, 0.22f);
  c[ImGuiCol_ButtonHovered] = WithAlpha(accent, 0.42f);
  c[ImGuiCol_ButtonActive] = WithAlpha(accent, 0.62f);
  c[ImGuiCol_Header] = WithAlpha(accent, 0.22f);
  c[ImGuiCol_HeaderHovered] = WithAlpha(accent, 0.36f);
  c[ImGuiCol_HeaderActive] = WithAlpha(accent, 0.52f);
  c[ImGuiCol_NavCursor] = accent;
  s.WindowRounding = 10.0f;
  s.FrameRounding = 7.0f;
  s.GrabRounding = 7.0f;
  s.ScrollbarRounding = 8.0f;
  s.WindowPadding = touch ? ImVec2(14, 12) : ImVec2(10, 8);
  s.FramePadding = touch ? ImVec2(10, 9) : ImVec2(8, 5);
  s.ItemSpacing = touch ? ImVec2(9, 8) : ImVec2(8, 6);
  s.GrabMinSize = touch ? 24.0f : 12.0f;
  s.ScrollbarSize = touch ? 18.0f : 14.0f;
  s.ScaleAllSizes(scale);
}

bool ToggleRow(const char* label, bool* value) {
  const float h = ImGui::GetFrameHeight();
  const float w = std::max(ImGui::GetContentRegionAvail().x, h * 3.0f);
  const ImVec2 p = ImGui::GetCursorScreenPos();
  ImGui::PushID(label);
  const bool pressed = ImGui::InvisibleButton("##row", ImVec2(w, h), ImGuiButtonFlags_EnableNav);
  ImGui::PopID();
  if (pressed) *value = !*value;
  ImDrawList* d = ImGui::GetWindowDrawList();
  const ImVec2 q(p.x + w, p.y + h);
  if (ImGui::IsItemHovered()) d->AddRectFilled(p, q, IM_COL32(255,255,255,18), 5.0f);
  d->AddText(ImVec2(p.x + 8.0f, p.y + (h - ImGui::GetTextLineHeight()) * 0.5f),
             ImGui::GetColorU32(ImGuiCol_Text), label);
  const float th = h * 0.58f, tw = th * 1.8f;
  const ImVec2 a(q.x - tw - 8.0f, p.y + (h-th)*0.5f), b(a.x+tw,a.y+th);
  d->AddRectFilled(a,b,*value ? IM_COL32(92,184,72,255) : IM_COL32(90,96,98,190),th*0.5f);
  const float r = th * 0.38f;
  d->AddCircleFilled(ImVec2(*value ? b.x-th*0.5f : a.x+th*0.5f,a.y+th*0.5f),r,IM_COL32(255,255,255,255));
  return pressed;
}

bool PageTab(const char* label, bool active) {
  ImGui::PushStyleColor(ImGuiCol_Button, active ? ImVec4(0.25f,0.55f,0.20f,0.95f) : ImVec4(0.12f,0.14f,0.15f,0.95f));
  ImGui::PushStyleColor(ImGuiCol_ButtonHovered, ImVec4(0.34f,0.68f,0.27f,1.0f));
  const bool pressed = ImGui::Button(label);
  ImGui::PopStyleColor(2);
  return pressed;
}
}  // namespace gtav::native::menu_style
