import flet as ft

def main(page: ft.Page):
    # --- 🎨 Futuristic Theme Setup ---
    page.title = "FAST BROWSER PRO - MOBILE"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.bgcolor = "#050508"  # PyQt5 එකේ පාවිච්චි කරපු dark background එක
    accent_color = "#00f2ff"  # Ultra Cyan accent
    
    # 🌍 Web View (The Engine)
    web_view = ft.WebView(
        url="https://www.google.com",
        expand=True,
        on_page_started=lambda _: print("Engine: Loading..."),
        on_page_ended=lambda _: print("Engine: Ready"),
    )

    # 🔗 Navigation Logic
    def navigate(e):
        url = url_input.value
        if not url.startswith("http"):
            url = "https://" + url
        web_view.url = url
        page.update()

    # ✍️ Futuristic Address Bar (PyQt5 Style)
    url_input = ft.TextField(
        value="https://www.google.com",
        expand=True,
        border_radius=15,
        height=48,
        bgcolor="rgba(30, 30, 45, 0.7)",
        color="white",
        focused_border_color=accent_color,
        content_padding=ft.padding.only(left=20, right=10),
        on_submit=navigate,
        hint_text="Explore the web...",
    )

    # --- 🚀 Top Navbar Construction ---
    navbar = ft.Container(
        content=ft.Row(
            [
                ft.IconButton(ft.icons.MENU, icon_color=accent_color),
                url_input,
                ft.IconButton(
                    icon=ft.icons.SEARCH_ROUNDED, 
                    icon_color="black",
                    bgcolor=accent_color, # Cyan background for search
                    on_click=navigate
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        padding=10,
        bgcolor="#191923", # Card background color
        border=ft.border.only(bottom=ft.BorderSide(1, accent_color)), # Bottom neon line
    )

    # --- 📱 Layout Assembly ---
    page.add(
        navbar,
        web_view
    )

# Android 7+ වලට වඩාත් ගැලපෙන පරිදි App එක Run කිරීම
ft.app(target=main, view=ft.AppView.FLET_APP)