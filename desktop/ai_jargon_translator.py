import ctypes
import json
import os
import re
import sys
import time
import traceback
import urllib.parse
from ctypes import wintypes
from pathlib import Path


APP_NAME = "AI 黑话翻译器"
APP_VERSION = "v0.2.1"
DOUBLE_CTRL_LABEL = "双击 Ctrl"
GITHUB_REPO = os.environ.get("AI_JARGON_GITHUB_REPO", "matongAI-lab/ai-jargon-translator")
MISSING_TERM_ISSUE_URL = f"https://github.com/{GITHUB_REPO}/issues/new"

WM_DESTROY = 0x0002
WM_COMMAND = 0x0111
WM_SETFONT = 0x0030
WM_PAINT = 0x000F
WM_CTLCOLORSTATIC = 0x0138
WM_APP_EXPLAIN = 0x8001

WM_KEYUP = 0x0101
WM_SYSKEYUP = 0x0105
WH_KEYBOARD_LL = 13

WS_EX_TOPMOST = 0x00000008
WS_OVERLAPPEDWINDOW = 0x00CF0000
WS_VISIBLE = 0x10000000
WS_CHILD = 0x40000000
WS_BORDER = 0x00800000

SS_LEFT = 0x00000000
BS_PUSHBUTTON = 0x00000000

VK_C = 0x43
VK_CONTROL = 0x11
VK_LCONTROL = 0xA2
VK_RCONTROL = 0xA3
VK_MENU = 0x12
KEYEVENTF_KEYUP = 0x0002
LLKHF_INJECTED = 0x00000010

SW_SHOW = 5
SW_SHOWNORMAL = 1
HWND_TOPMOST = -1
SWP_NOSIZE = 0x0001
SWP_NOMOVE = 0x0002
SWP_SHOWWINDOW = 0x0040
CW_USEDEFAULT = 0x80000000
IDC_ARROW = 32512
COLOR_WINDOW = 5

MB_OK = 0x00000000
MB_ICONINFORMATION = 0x00000040
MB_ICONWARNING = 0x00000030
MB_TOPMOST = 0x00040000
MB_SETFOREGROUND = 0x00010000

TRANSPARENT = 1
PS_SOLID = 0
CF_UNICODETEXT = 13
GMEM_MOVEABLE = 0x0002

BUTTON_CLIPBOARD = 1001
BUTTON_REQUEST_TERM = 1002
BUTTON_QUIT = 1003
LOG_PATH = Path(os.environ.get("TEMP") or ".") / "ai-jargon-translator.log"


if not sys.platform.startswith("win"):
    raise SystemExit("AI 黑话翻译器桌面 MVP 目前只支持 Windows。")


user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)


LRESULT = ctypes.c_ssize_t
HCURSOR = wintypes.HANDLE

WNDPROC = ctypes.WINFUNCTYPE(LRESULT, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)


class WNDCLASSW(ctypes.Structure):
    _fields_ = [
        ("style", wintypes.UINT),
        ("lpfnWndProc", WNDPROC),
        ("cbClsExtra", ctypes.c_int),
        ("cbWndExtra", ctypes.c_int),
        ("hInstance", wintypes.HINSTANCE),
        ("hIcon", wintypes.HICON),
        ("hCursor", HCURSOR),
        ("hbrBackground", wintypes.HBRUSH),
        ("lpszMenuName", wintypes.LPCWSTR),
        ("lpszClassName", wintypes.LPCWSTR),
    ]


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]


class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_void_p),
    ]


class PAINTSTRUCT(ctypes.Structure):
    _fields_ = [
        ("hdc", wintypes.HDC),
        ("fErase", wintypes.BOOL),
        ("rcPaint", wintypes.RECT),
        ("fRestore", wintypes.BOOL),
        ("fIncUpdate", wintypes.BOOL),
        ("rgbReserved", wintypes.BYTE * 32),
    ]


user32.RegisterClassW.argtypes = [ctypes.POINTER(WNDCLASSW)]
user32.RegisterClassW.restype = wintypes.ATOM
user32.CreateWindowExW.argtypes = [
    wintypes.DWORD,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR,
    wintypes.DWORD,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    wintypes.HWND,
    wintypes.HMENU,
    wintypes.HINSTANCE,
    wintypes.LPVOID,
]
user32.CreateWindowExW.restype = wintypes.HWND
user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.DefWindowProcW.restype = LRESULT
user32.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.SetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
user32.EnableWindow.argtypes = [wintypes.HWND, wintypes.BOOL]
user32.EnableWindow.restype = wintypes.BOOL
user32.BeginPaint.argtypes = [wintypes.HWND, ctypes.POINTER(PAINTSTRUCT)]
user32.BeginPaint.restype = wintypes.HDC
user32.EndPaint.argtypes = [wintypes.HWND, ctypes.POINTER(PAINTSTRUCT)]
user32.MessageBoxW.argtypes = [wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.UINT]
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HANDLE
user32.CallNextHookEx.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.UnhookWindowsHookEx.argtypes = [wintypes.HANDLE]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short
user32.FillRect.argtypes = [wintypes.HDC, ctypes.POINTER(wintypes.RECT), wintypes.HBRUSH]
user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL
user32.CloseClipboard.restype = wintypes.BOOL
user32.EmptyClipboard.restype = wintypes.BOOL
user32.IsClipboardFormatAvailable.argtypes = [wintypes.UINT]
user32.IsClipboardFormatAvailable.restype = wintypes.BOOL
user32.GetClipboardData.argtypes = [wintypes.UINT]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
user32.SetClipboardData.restype = wintypes.HANDLE
user32.keybd_event.argtypes = [wintypes.BYTE, wintypes.BYTE, wintypes.DWORD, wintypes.ULONG]
kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = wintypes.HINSTANCE
kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = wintypes.LPVOID
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
gdi32.CreateSolidBrush.argtypes = [wintypes.COLORREF]
gdi32.CreateSolidBrush.restype = wintypes.HBRUSH
gdi32.CreatePen.argtypes = [ctypes.c_int, ctypes.c_int, wintypes.COLORREF]
gdi32.CreatePen.restype = wintypes.HPEN
gdi32.SelectObject.argtypes = [wintypes.HDC, wintypes.HGDIOBJ]
gdi32.SelectObject.restype = wintypes.HGDIOBJ
gdi32.RoundRect.argtypes = [wintypes.HDC, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int]
gdi32.SetBkMode.argtypes = [wintypes.HDC, ctypes.c_int]
gdi32.SetBkMode.restype = ctypes.c_int
gdi32.SetTextColor.argtypes = [wintypes.HDC, wintypes.COLORREF]
gdi32.SetTextColor.restype = wintypes.COLORREF
shell32.ShellExecuteW.argtypes = [
    wintypes.HWND,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR,
    ctypes.c_int,
]
shell32.ShellExecuteW.restype = wintypes.HINSTANCE


def resource_path(*parts):
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS).joinpath(*parts)
    return Path(__file__).resolve().parents[1].joinpath(*parts)


def rgb(red, green, blue):
    return red | (green << 8) | (blue << 16)


def log(message):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    try:
        with LOG_PATH.open("a", encoding="utf-8") as file:
            file.write(f"[{timestamp}] {message}\n")
    except OSError:
        pass


def normalize_text(value):
    value = str(value or "")
    value = re.sub(r"\s+", " ", value)
    return value.strip(" \t\r\n\"'`“”‘’.,;:!?()[]{}<>《》【】（）。，、；：！？")


def normalize_key(value):
    return normalize_text(value).casefold()


def alias_matches_text(alias_key, text_key):
    if not alias_key:
        return False

    ascii_like = re.fullmatch(r"[a-z0-9 ._+#:/-]+", alias_key) is not None
    if ascii_like:
        pattern = rf"(?<![a-z0-9_]){re.escape(alias_key)}(?![a-z0-9_])"
        return re.search(pattern, text_key) is not None

    return alias_key in text_key


class TermStore:
    def __init__(self, path):
        self.path = Path(path)
        self.terms = []
        self.aliases = {}
        self.load()

    def load(self):
        with self.path.open("r", encoding="utf-8") as file:
            payload = json.load(file)

        terms = payload.get("terms", [])
        aliases = {}

        for item in terms:
            item_aliases = [item.get("term", ""), *item.get("aliases", [])]
            for alias in item_aliases:
                key = normalize_key(alias)
                if key:
                    aliases[key] = item

        self.terms = terms
        self.aliases = aliases

    def find(self, text):
        cleaned = normalize_text(text)
        if not cleaned:
            return None, ""

        key = normalize_key(cleaned)
        if key in self.aliases:
            return self.aliases[key], cleaned

        candidates = []
        for alias_key, item in self.aliases.items():
            if len(alias_key) < 2:
                continue
            if alias_matches_text(alias_key, key):
                candidates.append((len(alias_key), item))

        if not candidates:
            return None, cleaned

        candidates.sort(key=lambda value: value[0], reverse=True)
        return candidates[0][1], cleaned


class AIJargonTranslatorApp:
    def __init__(self):
        self.hinstance = kernel32.GetModuleHandleW(None)
        self.class_name = "AIJargonTranslatorWindow"
        self.wnd_proc = WNDPROC(self.window_proc)
        self.keyboard_proc_ref = HOOKPROC(self.keyboard_proc)
        self.keyboard_hook = None
        self.hwnd = None
        self.status_hwnd = None
        self.detail_hwnd = None
        self.result_title_hwnd = None
        self.result_summary_hwnd = None
        self.result_plain_hwnd = None
        self.result_example_hwnd = None
        self.request_term_button_hwnd = None
        self.stat_count_hwnd = None
        self.stat_mode_hwnd = None
        self.stat_privacy_hwnd = None
        self.label_colors = {}
        self.last_missing_term = ""
        self.last_ctrl_up_at = 0.0
        self.is_explaining = False
        self.color_bg = rgb(247, 247, 245)
        self.color_card = rgb(255, 255, 255)
        self.color_soft = rgb(242, 244, 247)
        self.color_border = rgb(225, 228, 232)
        self.color_text = rgb(17, 24, 39)
        self.color_muted = rgb(96, 104, 116)
        self.color_accent = rgb(37, 99, 235)
        self.color_warning = rgb(180, 83, 9)
        self.bg_brush = gdi32.CreateSolidBrush(self.color_bg)
        self.card_brush = gdi32.CreateSolidBrush(self.color_card)
        self.soft_brush = gdi32.CreateSolidBrush(self.color_soft)
        self.border_pen = gdi32.CreatePen(PS_SOLID, 1, self.color_border)
        self.soft_pen = gdi32.CreatePen(PS_SOLID, 1, rgb(238, 240, 243))
        self.font = self.create_font(17, 400)
        self.small_font = self.create_font(14, 400)
        self.title_font = self.create_font(31, 700)
        self.section_font = self.create_font(21, 700)
        self.metric_font = self.create_font(28, 700)
        self.terms = TermStore(resource_path("data", "terms.json"))

    def create_font(self, size, weight=400):
        return gdi32.CreateFontW(
            -size,
            0,
            0,
            0,
            weight,
            0,
            0,
            0,
            1,
            0,
            0,
            0,
            0,
            "Microsoft YaHei UI",
        )

    def run(self):
        log("app run start")
        self.register_window_class()
        log("window class registered")
        self.create_main_window()
        log(f"main window created hwnd={self.hwnd}")
        self.create_controls()
        log("controls created")
        self.register_hotkeys()
        log("hotkeys registered")
        self.register_keyboard_hook()
        log("keyboard hook registered")

        user32.ShowWindow(self.hwnd, SW_SHOW)
        user32.UpdateWindow(self.hwnd)
        user32.BringWindowToTop(self.hwnd)
        user32.SetForegroundWindow(self.hwnd)
        user32.SetWindowPos(self.hwnd, wintypes.HWND(HWND_TOPMOST), 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW)
        log("main window shown")
        self.show_result(
            "准备好了",
            f"选中 Claude、Codex、GPT 或编程里的术语，然后{DOUBLE_CTRL_LABEL}。",
            f"V2 使用内置本地词库，共 {len(self.terms.terms)} 个术语。不会自动上传你的选中文本。",
            "选中 approval_policy、MCP、Responses API 这类词试一下。",
        )

        message = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(message), None, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(message))
            user32.DispatchMessageW(ctypes.byref(message))
        log("message loop exited")

    def register_window_class(self):
        window_class = WNDCLASSW()
        window_class.lpfnWndProc = self.wnd_proc
        window_class.hInstance = self.hinstance
        window_class.lpszClassName = self.class_name
        window_class.hCursor = user32.LoadCursorW(None, IDC_ARROW)
        window_class.hbrBackground = self.bg_brush

        atom = user32.RegisterClassW(ctypes.byref(window_class))
        if not atom and ctypes.get_last_error() != 1410:
            raise ctypes.WinError(ctypes.get_last_error())

    def create_main_window(self):
        self.hwnd = user32.CreateWindowExW(
            WS_EX_TOPMOST,
            self.class_name,
            APP_NAME,
            WS_OVERLAPPEDWINDOW | WS_VISIBLE,
            220,
            160,
            780,
            600,
            None,
            None,
            self.hinstance,
            None,
        )
        if not self.hwnd:
            raise ctypes.WinError(ctypes.get_last_error())

    def create_controls(self):
        self.create_label(APP_NAME, 48, 42, 320, 42, font=self.title_font)
        self.create_label(f"{APP_VERSION} · 本地词库版", 604, 48, 116, 24, font=self.small_font, color=self.color_accent)
        self.create_label(
            "选中任意应用里的 AI / 编程黑话，双击 Ctrl，解释会显示在这个置顶窗口里。",
            48,
            92,
            620,
            30,
            color=self.color_muted,
        )
        self.status_hwnd = self.create_label("正在启用双击 Ctrl...", 48, 126, 420, 24, font=self.small_font, color=self.color_muted)
        self.detail_hwnd = self.create_label("V2 暂不联网更新词库；V3 再加入在线词库入口。", 382, 126, 320, 24, font=self.small_font, color=self.color_muted)

        self.stat_count_hwnd = self.create_label(str(len(self.terms.terms)), 48, 194, 90, 34, font=self.metric_font)
        self.create_label("本地术语", 48, 230, 110, 24, font=self.small_font, color=self.color_muted)
        self.stat_mode_hwnd = self.create_label(DOUBLE_CTRL_LABEL, 296, 194, 140, 34, font=self.metric_font)
        self.create_label("唯一主触发方式", 296, 230, 140, 24, font=self.small_font, color=self.color_muted)
        self.stat_privacy_hwnd = self.create_label("离线", 544, 194, 90, 34, font=self.metric_font)
        self.create_label("不自动上传文本", 544, 230, 150, 24, font=self.small_font, color=self.color_muted)

        self.create_label("解释结果", 48, 294, 110, 30, font=self.section_font)
        self.result_title_hwnd = self.create_label("等待选词", 48, 334, 660, 30, font=self.section_font)
        self.result_summary_hwnd = self.create_label("", 48, 370, 660, 46, color=self.color_muted)
        self.result_plain_hwnd = self.create_label(
            "",
            48,
            420,
            660,
            56,
        )
        self.result_example_hwnd = self.create_label("", 48, 486, 660, 26, font=self.small_font, color=self.color_muted)
        self.create_button("解释剪贴板", BUTTON_CLIPBOARD, 48, 528, 120, 32)
        self.request_term_button_hwnd = self.create_button("提交缺词", BUTTON_REQUEST_TERM, 184, 528, 110, 32)
        user32.EnableWindow(self.request_term_button_hwnd, False)
        self.create_button("退出", BUTTON_QUIT, 642, 528, 82, 32)

    def create_label(self, text, x, y, width, height, font=None, color=None):
        hwnd = user32.CreateWindowExW(
            0,
            "STATIC",
            text,
            WS_CHILD | WS_VISIBLE | SS_LEFT,
            x,
            y,
            width,
            height,
            self.hwnd,
            None,
            self.hinstance,
            None,
        )
        user32.SendMessageW(hwnd, WM_SETFONT, font or self.font, True)
        self.label_colors[int(hwnd)] = color or self.color_text
        return hwnd

    def create_button(self, text, control_id, x, y, width, height):
        hwnd = user32.CreateWindowExW(
            0,
            "BUTTON",
            text,
            WS_CHILD | WS_VISIBLE | BS_PUSHBUTTON,
            x,
            y,
            width,
            height,
            self.hwnd,
            wintypes.HMENU(control_id),
            self.hinstance,
            None,
        )
        user32.SendMessageW(hwnd, WM_SETFONT, self.font, True)
        return hwnd

    def paint_window(self, hwnd):
        paint = PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(paint))
        try:
            self.fill_rect(hdc, 0, 0, 780, 600, self.bg_brush)
            self.draw_round_rect(hdc, 24, 24, 736, 156, 24, self.card_brush, self.soft_pen)
            self.draw_round_rect(hdc, 24, 172, 240, 260, 20, self.card_brush, self.soft_pen)
            self.draw_round_rect(hdc, 272, 172, 488, 260, 20, self.card_brush, self.soft_pen)
            self.draw_round_rect(hdc, 520, 172, 736, 260, 20, self.card_brush, self.soft_pen)
            self.draw_round_rect(hdc, 24, 276, 736, 516, 24, self.card_brush, self.soft_pen)
        finally:
            user32.EndPaint(hwnd, ctypes.byref(paint))

    def fill_rect(self, hdc, left, top, right, bottom, brush):
        rect = wintypes.RECT(left, top, right, bottom)
        user32.FillRect(hdc, ctypes.byref(rect), brush)

    def draw_round_rect(self, hdc, left, top, right, bottom, radius, brush, pen):
        old_brush = gdi32.SelectObject(hdc, brush)
        old_pen = gdi32.SelectObject(hdc, pen)
        gdi32.RoundRect(hdc, left, top, right, bottom, radius, radius)
        gdi32.SelectObject(hdc, old_pen)
        gdi32.SelectObject(hdc, old_brush)

    def register_hotkeys(self):
        self.set_status(f"已启用：{DOUBLE_CTRL_LABEL}")

    def register_keyboard_hook(self):
        self.keyboard_hook = user32.SetWindowsHookExW(WH_KEYBOARD_LL, self.keyboard_proc_ref, self.hinstance, 0)
        if not self.keyboard_hook:
            log(f"keyboard hook failed error={ctypes.get_last_error()}")
            self.set_status("双击 Ctrl 启用失败。可先 Ctrl+C，再点“解释剪贴板”。")
        else:
            self.set_status(f"已启用：{DOUBLE_CTRL_LABEL}")
            log(f"keyboard hook handle={int(self.keyboard_hook)}")

    def keyboard_proc(self, code, wparam, lparam):
        if code >= 0 and int(wparam) in (WM_KEYUP, WM_SYSKEYUP):
            event = ctypes.cast(lparam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
            if event.flags & LLKHF_INJECTED:
                return user32.CallNextHookEx(self.keyboard_hook, code, wparam, lparam)
            if event.vkCode in (VK_CONTROL, VK_LCONTROL, VK_RCONTROL):
                alt_down = user32.GetAsyncKeyState(VK_MENU) & 0x8000
                if not alt_down:
                    now = time.monotonic()
                    if 0 < now - self.last_ctrl_up_at <= 0.45:
                        log("double ctrl detected")
                        self.last_ctrl_up_at = 0.0
                        user32.PostMessageW(self.hwnd, WM_APP_EXPLAIN, 0, 0)
                    else:
                        self.last_ctrl_up_at = now

        return user32.CallNextHookEx(self.keyboard_hook, code, wparam, lparam)

    def window_proc(self, hwnd, message, wparam, lparam):
        if message == WM_PAINT:
            self.paint_window(hwnd)
            return 0

        if message == WM_CTLCOLORSTATIC:
            hdc = wintypes.HDC(wparam)
            control = int(lparam)
            gdi32.SetBkMode(hdc, TRANSPARENT)
            gdi32.SetTextColor(hdc, self.label_colors.get(control, self.color_text))
            return int(self.card_brush)

        if message == WM_COMMAND:
            control_id = int(wparam) & 0xFFFF
            log(f"WM_COMMAND control_id={control_id}")
            if control_id == BUTTON_CLIPBOARD:
                self.explain_clipboard_text()
                return 0
            if control_id == BUTTON_REQUEST_TERM:
                self.submit_missing_term()
                return 0
            if control_id == BUTTON_QUIT:
                user32.DestroyWindow(hwnd)
                return 0

        if message == WM_APP_EXPLAIN:
            self.explain_selected_text()
            return 0

        if message == WM_DESTROY:
            if self.keyboard_hook:
                user32.UnhookWindowsHookEx(self.keyboard_hook)
                self.keyboard_hook = None
            user32.PostQuitMessage(0)
            return 0

        return user32.DefWindowProcW(hwnd, message, wparam, lparam)

    def explain_clipboard_text(self):
        text = self.get_clipboard_text() or ""
        log(f"clipboard button clicked text={normalize_text(text)[:80]!r}")
        self.explain_text(text, source="clipboard")

    def reload_terms(self):
        try:
            self.terms.load()
            self.set_detail(f"已重新载入 {len(self.terms.terms)} 个本地术语。")
            self.show_result("词库已重载", f"当前共有 {len(self.terms.terms)} 个本地术语。", "可以继续选中术语，然后双击 Ctrl 触发解释。")
        except Exception as error:
            self.set_detail(f"词库读取失败：{error}")
            self.show_result("词库读取失败", str(error), "请检查 data/terms.json 是否是合法 JSON。", warning=True)

    def explain_selected_text(self):
        if self.is_explaining:
            log("skip explain because previous explain is still running")
            return

        self.is_explaining = True
        self.show_result("正在读取选区", "正在尝试复制当前选中的文字。", "如果目标软件不允许复制，请手动 Ctrl+C 后点击“解释剪贴板”。")
        log("hotkey explain selected text")
        try:
            self.wait_for_hotkey_release()
            original_text = self.get_clipboard_text()

            if original_text is not None:
                self.set_clipboard_text("")

            selected_text = ""
            for attempt in range(1, 3):
                self.send_ctrl_c()
                selected_text = self.wait_for_clipboard_text()
                log(f"copy attempt={attempt} selected={normalize_text(selected_text)[:80]!r}")
                if normalize_text(selected_text):
                    break

            fallback_text = original_text if original_text and len(normalize_text(original_text)) <= 80 else ""

            if not normalize_text(selected_text) and fallback_text:
                selected_text = fallback_text
                log(f"using clipboard fallback={normalize_text(selected_text)[:80]!r}")

            if original_text is not None:
                self.set_clipboard_text(original_text)

            self.explain_text(selected_text, source="selection")
        finally:
            self.is_explaining = False

    def wait_for_hotkey_release(self):
        deadline = time.time() + 1.2
        while time.time() < deadline:
            ctrl_down = user32.GetAsyncKeyState(VK_CONTROL) & 0x8000
            if not ctrl_down:
                return
            time.sleep(0.03)

    def wait_for_clipboard_text(self):
        deadline = time.time() + 0.8
        text = ""
        while time.time() < deadline:
            text = self.get_clipboard_text() or ""
            if normalize_text(text):
                return text
            time.sleep(0.05)
        return text

    def explain_text(self, text, source):
        term, cleaned = self.terms.find(text)
        if not cleaned:
            self.set_missing_term("")
            message = "没有读到选中文字。" if source == "selection" else "剪贴板里没有可解释的文字。"
            self.show_result("未读取到术语", message, f"先选中术语，再按 {DOUBLE_CTRL_LABEL}。也可以先 Ctrl+C，再点“解释剪贴板”。", warning=True)
            return

        if not term:
            preview = cleaned if len(cleaned) <= 80 else f"{cleaned[:77]}..."
            self.set_missing_term(preview)
            self.show_result(
                "暂未收录",
                f"词库里还没有：{preview}",
                "可以点击「提交缺词」打开 GitHub issue 预填页。程序只带术语，不自动上传上下文。",
                "你确认后，这个词会进入项目的缺词池。",
                warning=True,
            )
            return

        self.set_missing_term("")
        category = term.get("category", "")
        summary = term.get("summary", "暂无摘要。")
        plain = term.get("plain", "暂无解释。")
        example = term.get("example", "")
        title = f"{term.get('term', cleaned)}{f' · {category}' if category else ''}"
        self.show_result(title, summary, plain, example=example)

    def set_missing_term(self, term):
        self.last_missing_term = normalize_text(term)
        if self.request_term_button_hwnd:
            user32.EnableWindow(self.request_term_button_hwnd, bool(self.last_missing_term))

    def submit_missing_term(self):
        term = self.last_missing_term
        if not term:
            self.show_result("没有可提交的缺词", "当前没有未收录术语。", "先选中一个词并触发解释，如果词库未收录，再点击「提交缺词」。", warning=True)
            return

        body = (
            "## 术语\n\n"
            "```text\n"
            f"术语：{term}\n"
            "常见别名：\n"
            "出现在哪里：AI 黑话翻译器\n"
            "```\n\n"
            "## 你希望怎么解释\n\n"
            "请维护者补充这个术语的大白话解释。\n\n"
            "## 原文上下文\n\n"
            "程序没有自动上传上下文。用户可以在确认无敏感信息后手动补充。\n"
        )
        query = urllib.parse.urlencode(
            {
                "template": "term_request.md",
                "title": f"[Term] {term}",
                "labels": "glossary",
                "body": body,
            },
            quote_via=urllib.parse.quote,
        )
        url = f"{MISSING_TERM_ISSUE_URL}?{query}"
        log(f"open missing term issue term={term!r}")
        result = shell32.ShellExecuteW(self.hwnd, "open", url, None, None, SW_SHOWNORMAL)
        if int(result) <= 32:
            self.show_result("打开 GitHub 失败", f"术语：{term}", f"请手动打开：{url}", warning=True)
            return

        self.show_result(
            "已打开缺词提交页",
            f"术语：{term}",
            "浏览器里已经预填 GitHub issue。请你确认没有敏感信息后，再点击提交。",
            "这一步不会由软件自动提交。",
        )

    def show_result(self, title, summary, plain, example="", warning=False):
        if self.result_title_hwnd:
            prefix = "[提示] " if warning else ""
            user32.SetWindowTextW(self.result_title_hwnd, f"{prefix}{title}")
        if self.result_summary_hwnd:
            user32.SetWindowTextW(self.result_summary_hwnd, summary)
        if self.result_plain_hwnd:
            user32.SetWindowTextW(self.result_plain_hwnd, plain)
        if self.result_example_hwnd:
            user32.SetWindowTextW(self.result_example_hwnd, f"例子：{example}" if example else "")

        if self.hwnd:
            user32.SetWindowPos(self.hwnd, wintypes.HWND(HWND_TOPMOST), 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW)

    def set_status(self, text):
        if self.status_hwnd:
            user32.SetWindowTextW(self.status_hwnd, text)

    def set_detail(self, text):
        if self.detail_hwnd:
            user32.SetWindowTextW(self.detail_hwnd, text)

    def send_ctrl_c(self):
        user32.keybd_event(VK_MENU, 0, KEYEVENTF_KEYUP, 0)
        user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)
        time.sleep(0.04)
        user32.keybd_event(VK_CONTROL, 0, 0, 0)
        user32.keybd_event(VK_C, 0, 0, 0)
        time.sleep(0.03)
        user32.keybd_event(VK_C, 0, KEYEVENTF_KEYUP, 0)
        user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

    def get_clipboard_text(self):
        text = None
        if not user32.OpenClipboard(self.hwnd):
            log(f"OpenClipboard failed error={ctypes.get_last_error()}")
            return None

        try:
            if user32.IsClipboardFormatAvailable(CF_UNICODETEXT):
                handle = user32.GetClipboardData(CF_UNICODETEXT)
                log(f"GetClipboardData handle={int(handle) if handle else 0}")
                if handle:
                    pointer = kernel32.GlobalLock(handle)
                    if pointer:
                        text = ctypes.wstring_at(pointer)
                        kernel32.GlobalUnlock(handle)
            else:
                log("clipboard has no unicode text")
        finally:
            user32.CloseClipboard()

        return text

    def set_clipboard_text(self, text):
        encoded = (text + "\0").encode("utf-16-le")
        handle = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(encoded))
        if not handle:
            return False

        pointer = kernel32.GlobalLock(handle)
        if not pointer:
            return False

        ctypes.memmove(pointer, encoded, len(encoded))
        kernel32.GlobalUnlock(handle)

        if not user32.OpenClipboard(self.hwnd):
            return False

        try:
            user32.EmptyClipboard()
            user32.SetClipboardData(CF_UNICODETEXT, handle)
            return True
        finally:
            user32.CloseClipboard()


def main():
    try:
        log("main start")
        app = AIJargonTranslatorApp()
        app.run()
    except Exception:
        error = traceback.format_exc()
        log(error)
        user32.MessageBoxW(None, error, f"{APP_NAME} 启动失败", MB_OK | MB_ICONWARNING | MB_TOPMOST | MB_SETFOREGROUND)


if __name__ == "__main__":
    main()
