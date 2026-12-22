#pragma once
#include <imgui.h>
namespace gtav::native::menu_style {
void LoadFont(ImGuiIO& io, float size_px);
void ApplyTheme(float scale, bool touch);
bool ToggleRow(const char* label, bool* value);
bool PageTab(const char* label, bool active);
}
