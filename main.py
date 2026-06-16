import os
import flet as ft
import flet_video as ftv
import webbrowser
import threading

def main(page: ft.Page):

    # =========================================================
    # PAGE SETTINGS (Optimized for Fixed Header Layout)
    # =========================================================
    page.title = "Langelihle Zwane - GitHub Manager & Mining Engineering Portfolio"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.spacing = 0
    page.bgcolor = "#f0f7ff"
    page.scroll = None

    # =========================================================
    # BLUE MINING & ENGINEERING PALETTE
    # =========================================================
    PRIMARY_BLUE = "#0059b3"
    ACCENT_BLUE = "#0073e6"
    DEEP_NAVY = "#003366"
    LIGHT_BG = "#f0f7ff"
    SECTION_BLUE = "#e6f0ff"
    SECTION_DEEP = "#d9e9ff"
    BG_WHITE = "#ffffff"
    TEXT_GREY = "#2c3e4e"
    AVATAR_BG = "#e6f0ff"
    SUBTEXT_GREY = "#5c7a8c"
    CARD_BG = "#fbfdff"
    BORDER_COLOR = "#cce0ff"
    
    DARK_CARD_BG = "#004080"
    DARK_TEXT_WHITE = "#ffffff"

    def open_image_zoom(title: str, image_file: str):
        zoom_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(title, color=PRIMARY_BLUE, weight=ft.FontWeight.BOLD),
            content=ft.Container(
                width=500,
                height=600,
                bgcolor=BG_WHITE,
                padding=10,
                border_radius=8,
                content=ft.Image(src=f"/images/{image_file}", fit="contain"),
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda e: close_image_zoom(zoom_dialog)),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.show_dialog(zoom_dialog)

    def close_image_zoom(dialog):
        page.pop_dialog()

    def get_uniform_border(width: int, color: str):
        return ft.Border(
            top=ft.BorderSide(width, color),
            bottom=ft.BorderSide(width, color),
            left=ft.BorderSide(width, color),
            right=ft.BorderSide(width, color),
        )

    def create_section_header(title: str, subtitle: str):
        return ft.Column(
            spacing=8,
            controls=[
                ft.Text(
                    title, 
                    size=28, 
                    weight=ft.FontWeight.BOLD, 
                    color=PRIMARY_BLUE, 
                    style=ft.TextStyle(letter_spacing=1.2)
                ),
                ft.Text(subtitle, size=15, color=TEXT_GREY),
                ft.Container(height=4, width=60, bgcolor=ACCENT_BLUE, border_radius=2),
                ft.Container(height=15)
            ]
        )

    def create_skill_chip(label: str, level: float):
        return ft.Container(
            bgcolor=BG_WHITE,
            padding=ft.Padding(16, 12, 16, 12),
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            content=ft.Column([
                ft.Row([
                    ft.Text(label, weight=ft.FontWeight.W_600, color=DEEP_NAVY, size=14),
                    ft.Text(f"{int(level*100)}%", weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE, size=12)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Container(height=6),
                ft.Stack([
                    ft.Container(height=4, bgcolor="#d9e9ff", border_radius=2, expand=True),
                    ft.Container(height=4, bgcolor=PRIMARY_BLUE, border_radius=2, width=120 * level)
                ])
            ])
        )

    def create_info_card(title: str, body: str, icon=ft.Icons.CHECK_CIRCLE):
        return ft.Container(
            bgcolor=BG_WHITE,
            padding=20,
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row([
                        ft.Icon(icon, color=PRIMARY_BLUE, size=24),
                        ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                    ]),
                    ft.Text(body, color=TEXT_GREY, size=13),
                ],
            ),
        )

    def create_phone_image_card(title: str, image_file: str, description: str = ""):
        """Creates a phone-sized clickable image card with zoom functionality"""
        img_control = ft.Image(
            src=f"/images/{image_file}",
            height=400,
            width=220,
            fit="contain",
            scale=1.0,
            animate_scale=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        )
        
        card_design = ft.Container(
            bgcolor=BG_WHITE,
            padding=15,
            border_radius=10,
            border=get_uniform_border(1, BORDER_COLOR),
            on_click=lambda e, title=title, file=image_file: open_image_zoom(title, file),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                controls=[
                    ft.Container(
                        height=400,
                        width=220,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        border_radius=8,
                        bgcolor=LIGHT_BG,
                        alignment=ft.Alignment(0, 0),
                        content=img_control,
                    ),
                    ft.Text(title, weight=ft.FontWeight.BOLD, color=DEEP_NAVY, text_align=ft.TextAlign.CENTER, size=14),
                    ft.Text(description, color=SUBTEXT_GREY, size=11, text_align=ft.TextAlign.CENTER) if description else ft.Container(),
                    ft.Text("Click to zoom", color=ACCENT_BLUE, size=10, text_align=ft.TextAlign.CENTER),
                ],
            ),
        )
        
        def on_hover(e):
            if e.data == "true":
                img_control.scale = 1.05
                card_design.shadow = ft.BoxShadow(blur_radius=12, color=ACCENT_BLUE, spread_radius=1)
            else:
                img_control.scale = 1.0
                card_design.shadow = None
            card_design.update()
            img_control.update()
        
        card_design.on_hover = on_hover
        
        return ft.Container(col={"sm": 12, "md": 6, "lg": 4}, content=card_design)

    def create_certificate_card(title: str, image_file: str):
        """Creates a normal-sized certificate card (not phone-sized)"""
        img_control = ft.Image(
            src=f"/images/{image_file}",
            height=200,
            width=300,
            fit="contain",
            scale=1.0,
            animate_scale=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        )
        
        card_design = ft.Container(
            bgcolor=DARK_CARD_BG,
            padding=15,
            border_radius=10,
            border=get_uniform_border(1, ACCENT_BLUE),
            on_click=lambda e, title=title, file=image_file: open_image_zoom(title, file),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Container(
                        height=200,
                        width=300,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        border_radius=6,
                        bgcolor=BG_WHITE,
                        alignment=ft.Alignment(0, 0),
                        content=img_control,
                    ),
                    ft.Container(height=6),
                    ft.Text(title, weight=ft.FontWeight.BOLD, color=DARK_TEXT_WHITE, text_align=ft.TextAlign.CENTER, size=14, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                    ft.Text("Click to zoom", color="#cce0ff", size=11, text_align=ft.TextAlign.CENTER),
                ],
            ),
        )

        def make_hover_handler(target_img):
            def handle_hover(e):
                if e.data == "true":
                    target_img.scale = 1.05
                    card_design.shadow = ft.BoxShadow(blur_radius=12, color=ACCENT_BLUE)
                else:
                    target_img.scale = 1.0
                    card_design.shadow = None
                card_design.update()
                target_img.update()
            return handle_hover
        
        card_design.on_hover = make_hover_handler(img_control)
        return ft.Container(col={"sm": 12, "md": 6, "lg": 4}, content=card_design)

    # =========================================================
    # NAVIGATION SYSTEM
    # =========================================================
    current_page_key = {"value": "overview"}
    nav_buttons = {}

    def build_page_view(section_control, page_key):
        return ft.Column(
            key=f"page-{page_key}",
            expand=True,
            scroll=ft.ScrollMode.ALWAYS,
            spacing=0,
            controls=[section_control],
        )

    def navigate_to(page_key):
        current_page_key["value"] = page_key
        page_switcher.content = build_page_view(portfolio_pages[page_key], page_key)
        for key, button in nav_buttons.items():
            button.style = ft.ButtonStyle(
                color=BG_WHITE if key == page_key else "#cce0ff",
                overlay_color="#0073e6",
            )
        page.update()

    # =========================================================
    # SECTIONS DEFINITIONS
    # =========================================================
    
    def hire_button_click(e):
        webbrowser.open("mailto:zwanelangaboy@gmail.com?subject=Hiring Inquiry for Langelihle Zwane - GitHub Manager&body=Dear Langelihle,%0D%0A%0D%0AI came across your portfolio and would like to discuss a potential opportunity for GitHub management...")

    # Stats row component - GitHub focused
    stat_items = [
        {"number": "45+", "label": "Commits Managed", "icon": "🐙"},
        {"number": "12", "label": "PRs Reviewed", "icon": "📋"},
        {"number": "3", "label": "Contributors", "icon": "👥"},
        {"number": "95%", "label": "Code Coverage", "icon": "📊"},
    ]
    
    stat_cards = []
    for stat in stat_items:
        stat_cards.append(
            ft.Container(
                bgcolor=BG_WHITE,
                padding=15,
                border_radius=8,
                border=get_uniform_border(1, BORDER_COLOR),
                expand=True,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=5,
                    controls=[
                        ft.Text(stat["icon"], size=28),
                        ft.Text(stat["number"], size=24, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                        ft.Text(stat["label"], size=11, color=SUBTEXT_GREY),
                    ]
                )
            )
        )

    # Featured expertise tags - GitHub focused
    expertise_tags = [
        "GitHub Management", "CI/CD Pipelines", "Version Control", "Code Review",
        "Repository Organization", "Branch Protection", "Git Flow", "Issue Tracking"
    ]
    
    expertise_row = ft.Row(wrap=True, spacing=8, controls=[
        ft.Container(
            content=ft.Text(tag, size=12, color=DEEP_NAVY),
            bgcolor=SECTION_BLUE,
            padding=ft.Padding(12, 6, 12, 6),
            border_radius=20,
        ) for tag in expertise_tags
    ])

    # Recent highlights as horizontal scrollable cards
    highlight_items = [
        {"title": "GitHub Actions Setup", "desc": "CI/CD pipeline with automated testing", "date": "May 2026"},
        {"title": "Branch Protection Rules", "desc": "Enforced code quality standards", "date": "Apr 2026"},
        {"title": "Team Onboarding", "desc": "Added 3 new contributors", "date": "Mar 2026"},
    ]
    
    highlight_cards = []
    for item in highlight_items:
        highlight_cards.append(
            ft.Container(
                width=220,
                bgcolor=BG_WHITE,
                padding=15,
                border_radius=8,
                border=get_uniform_border(1, BORDER_COLOR),
                content=ft.Column(
                    spacing=8,
                    controls=[
                        ft.Text(item["title"], size=14, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                        ft.Text(item["desc"], size=11, color=SUBTEXT_GREY),
                        ft.Text(item["date"], size=10, color=ACCENT_BLUE),
                    ]
                )
            )
        )

    # HERO SECTION
    hero_section = ft.Container(
        key="overview",
        bgcolor=LIGHT_BG,
        padding=ft.Padding(40, 50, 40, 60),
        content=ft.Column(
            spacing=30,
            controls=[
                ft.ResponsiveRow(
                    controls=[
                        ft.Column(
                            col={"sm": 12, "md": 7},
                            spacing=20,
                            controls=[
                                ft.Container(
                                    bgcolor=BG_WHITE,
                                    padding=30,
                                    border_radius=12,
                                    border=get_uniform_border(1, BORDER_COLOR),
                                    content=ft.Column(
                                        spacing=15,
                                        controls=[
                                            ft.Row([
                                                ft.Container(
                                                    bgcolor=ACCENT_BLUE,
                                                    padding=ft.Padding(10, 4, 10, 4),
                                                    border_radius=20,
                                                    content=ft.Text("GITHUB MANAGER & MINING ENGINEERING STUDENT", size=11, weight=ft.FontWeight.BOLD, color=BG_WHITE)
                                                ),
                                            ]),
                                            ft.Text("Langelihle Zwane", size=44, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                            ft.Text(
                                                "Experienced GitHub Manager specializing in repository organization, CI/CD pipeline implementation, and team collaboration. I lead version control strategies, enforce code quality standards, and streamline development workflows.",
                                                size=15, color=TEXT_GREY, height=1.5
                                            ),
                                            ft.Divider(color=BORDER_COLOR),
                                            ft.Row(
                                                spacing=12,
                                                controls=[
                                                    ft.TextButton(
                                                        "Email Me",
                                                        style=ft.ButtonStyle(bgcolor=PRIMARY_BLUE, color=BG_WHITE, shape=ft.RoundedRectangleBorder(radius=6), padding=12),
                                                        on_click=hire_button_click,
                                                    ),
                                                    ft.TextButton(
                                                        "Download CV",
                                                        icon=ft.Icons.DOWNLOAD,
                                                        style=ft.ButtonStyle(bgcolor=DEEP_NAVY, color=BG_WHITE, shape=ft.RoundedRectangleBorder(radius=6), padding=12),
                                                        url="/cv.pdf",
                                                    ),
                                                    ft.TextButton(
                                                        "GitHub",
                                                        icon=ft.Icons.CODE,
                                                        style=ft.ButtonStyle(bgcolor=ACCENT_BLUE, color=BG_WHITE, shape=ft.RoundedRectangleBorder(radius=6), padding=12),
                                                        url="https://github.com/zwanelangaboy-blip",
                                                    ),
                                                ]
                                            ),
                                        ]
                                    ),
                                ),
                            ],
                        ),
                        ft.Column(
                            col={"sm": 12, "md": 5},
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=200,
                                    height=200,
                                    border_radius=100,
                                    bgcolor=AVATAR_BG,
                                    border=get_uniform_border(3, PRIMARY_BLUE),
                                    content=ft.Image(src="/images/profile.JPG", width=200, height=200, border_radius=100, fit="cover"),
                                ),
                                ft.Container(height=12),
                                ft.Text("GitHub Manager @ OreGuide", size=13, color=ACCENT_BLUE, weight=ft.FontWeight.BOLD),
                                ft.Text("zwanelangaboy@gmail.com", size=12, color=SUBTEXT_GREY),
                                ft.Text("+264 81 319 9809", size=12, color=SUBTEXT_GREY),
                            ]
                        ),
                    ]
                ),
                
                ft.Container(
                    padding=ft.Padding(0, 10, 0, 10),
                    content=ft.Row(spacing=15, controls=stat_cards),
                ),
                
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=20,
                    border_radius=10,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Text("GitHub Management Expertise", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                            expertise_row,
                        ]
                    )
                ),
                
                ft.Container(
                    padding=ft.Padding(0, 10, 0, 10),
                    content=ft.Column(
                        spacing=12,
                        controls=[
                            ft.Text("Recent GitHub Management Highlights", size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                            ft.Row(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=15,
                                controls=highlight_cards
                            ),
                        ]
                    )
                ),
                
                ft.Container(
                    bgcolor=SECTION_BLUE,
                    padding=15,
                    border_radius=8,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column([
                                ft.Text("Available for GitHub Management Roles", size=14, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                ft.Text("Repository Management | CI/CD | Team Collaboration", size=12, color=TEXT_GREY),
                            ]),
                            ft.TextButton(
                                "Contact Me",
                                style=ft.ButtonStyle(bgcolor=PRIMARY_BLUE, color=BG_WHITE, shape=ft.RoundedRectangleBorder(radius=6)),
                                on_click=hire_button_click,
                            )
                        ]
                    )
                ),
            ]
        ),
    )

    # SKILLS SECTION - GitHub focused
    skills_section = ft.Container(
        key="skills",
        bgcolor=SECTION_BLUE,
        padding=40,
        content=ft.Column([
            create_section_header("GITHUB MANAGEMENT COMPETENCIES", "Comprehensive skill matrix for repository management"),
            ft.ResponsiveRow([
                ft.Column(col={"sm": 12, "md": 6}, spacing=15, controls=[
                    ft.Text("Repository Management", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("Git Flow Strategy", 0.95),
                    create_skill_chip("Branch Protection Rules", 0.92),
                    create_skill_chip("Pull Request Review", 0.90),
                    create_skill_chip("Merge Conflict Resolution", 0.88),
                ]),
                ft.Column(col={"sm": 12, "md": 6}, spacing=15, controls=[
                    ft.Text("CI/CD & Automation", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("GitHub Actions", 0.88),
                    create_skill_chip("Automated Testing", 0.85),
                    create_skill_chip("Deployment Pipelines", 0.82),
                    create_skill_chip("Pre-commit Hooks", 0.80),
                ]),
            ], spacing=25),
            ft.ResponsiveRow([
                ft.Column(col={"sm": 12, "md": 6}, spacing=15, controls=[
                    ft.Text("Team Collaboration", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("Code Review Best Practices", 0.92),
                    create_skill_chip("Issue Tracking", 0.90),
                    create_skill_chip("Project Boards", 0.88),
                    create_skill_chip("Contributor Guidelines", 0.85),
                ]),
                ft.Column(col={"sm": 12, "md": 6}, spacing=15, controls=[
                    ft.Text("Documentation", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("README & Wiki", 0.92),
                    create_skill_chip("API Documentation", 0.85),
                    create_skill_chip("Contribution Guides", 0.90),
                    create_skill_chip("Technical Writing", 0.87),
                ]),
            ], spacing=25)
        ])
    )

    # CONTRIBUTION SECTION
    contribution_section = ft.Container(
        key="contribution",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=25,
            controls=[
                create_section_header("GITHUB MANAGEMENT CONTRIBUTION", "My role as GitHub Manager for OreGuide"),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "GitHub Manager Role",
                                "- Maintained repository structure\n- Set up branch protection\n- Managed pull request reviews\n- Enforced code quality standards\n- Resolved merge conflicts\n- Contributor onboarding",
                                ft.Icons.CODE,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Key Metrics Achieved",
                                "- 45+ commits managed\n- 12 pull requests processed\n- 3 contributors onboarded\n- 95% test coverage\n- 40% reduction in merge conflicts\n- 15min avg PR review time",
                                ft.Icons.FACT_CHECK,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "CI/CD Implementation",
                                "- GitHub Actions workflows\n- Automated testing pipeline\n- Pre-commit hooks\n- Dependency scanning\n- Automated changelog\n- Security scanning",
                                ft.Icons.SETTINGS,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Documentation",
                                "- Comprehensive README\n- CONTRIBUTING.md guide\n- Issue/PR templates\n- API documentation\n- Security policy\n- Onboarding checklist",
                                ft.Icons.BOOK,
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    # TIMELINE SECTION
    timeline_section = ft.Container(
        key="timeline",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("GITHUB MANAGEMENT JOURNEY", "8-week repository management implementation"),
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=25,
                    border_radius=10,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Container(
                                content=ft.Row([
                                    ft.Container(width=40, height=40, bgcolor=ACCENT_BLUE, border_radius=20, alignment=ft.Alignment(0, 0), content=ft.Text("1", color=BG_WHITE, weight=ft.FontWeight.BOLD)),
                                    ft.Text("Weeks 1-2: Repository Setup", size=16, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                ], spacing=15),
                                padding=10,
                            ),
                            ft.Text("- Created repository structure\n- Set up branch protection\n- Configured issue/PR templates\n- Established contribution guidelines", color=TEXT_GREY, size=13),
                            ft.Divider(color=BORDER_COLOR),
                            
                            ft.Container(
                                content=ft.Row([
                                    ft.Container(width=40, height=40, bgcolor=ACCENT_BLUE, border_radius=20, alignment=ft.Alignment(0, 0), content=ft.Text("2", color=BG_WHITE, weight=ft.FontWeight.BOLD)),
                                    ft.Text("Weeks 3-4: CI/CD Implementation", size=16, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                ], spacing=15),
                                padding=10,
                            ),
                            ft.Text("- Configured GitHub Actions\n- Set up automated testing\n- Added code quality checks\n- Created deployment workflows", color=TEXT_GREY, size=13),
                            ft.Divider(color=BORDER_COLOR),
                            
                            ft.Container(
                                content=ft.Row([
                                    ft.Container(width=40, height=40, bgcolor=ACCENT_BLUE, border_radius=20, alignment=ft.Alignment(0, 0), content=ft.Text("3", color=BG_WHITE, weight=ft.FontWeight.BOLD)),
                                    ft.Text("Weeks 5-6: Team Workflow", size=16, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                ], spacing=15),
                                padding=10,
                            ),
                            ft.Text("- Established code review process\n- Managed feature branches\n- Resolved merge conflicts\n- Conducted PR reviews", color=TEXT_GREY, size=13),
                            ft.Divider(color=BORDER_COLOR),
                            
                            ft.Container(
                                content=ft.Row([
                                    ft.Container(width=40, height=40, bgcolor=ACCENT_BLUE, border_radius=20, alignment=ft.Alignment(0, 0), content=ft.Text("4", color=BG_WHITE, weight=ft.FontWeight.BOLD)),
                                    ft.Text("Weeks 7-8: Documentation", size=16, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                ], spacing=15),
                                padding=10,
                            ),
                            ft.Text("- Completed comprehensive docs\n- Created API reference\n- Added examples\n- Optimized workflows", color=TEXT_GREY, size=13),
                        ],
                    ),
                ),
                ft.Container(
                    bgcolor=SECTION_BLUE,
                    padding=20,
                    border_radius=8,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                        controls=[
                            ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("45+", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("Commits", size=12, color=TEXT_GREY)]),
                            ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("12", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("PRs", size=12, color=TEXT_GREY)]),
                            ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("3", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("Contributors", size=12, color=TEXT_GREY)]),
                            ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("95%", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("Coverage", size=12, color=TEXT_GREY)]),
                        ]
                    )
                )
            ],
        ),
    )

    # OREGUIDE PROJECT SECTION
    oreGuide_images = [
        {"title": "Create Account", "file": "create account.jpeg", "description": "User registration flow"},
        {"title": "Scan Ore", "file": "scan ore.jpeg", "description": "Mineral scanning interface"},
        {"title": "Image Upload", "file": "image upload.jpeg", "description": "Upload ore samples"},
    ]
    
    oreGuide_cards = []
    for img in oreGuide_images:
        oreGuide_cards.append(create_phone_image_card(img["title"], img["file"], img["description"]))
    
    project_section = ft.Container(
        key="projects",
        bgcolor=BG_WHITE,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("OREGUIDE PROJECT", "GitHub managed repository"),
                ft.ResponsiveRow(spacing=20, run_spacing=20, controls=oreGuide_cards),
                ft.Container(
                    bgcolor=SECTION_BLUE,
                    padding=20,
                    border_radius=8,
                    content=ft.Column([
                        ft.Text("Repository Stats", size=16, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                        ft.TextButton("github.com/zwanelangaboy-blip", url="https://github.com/zwanelangaboy-blip", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                        ft.Container(height=10),
                        ft.Text("45+ commits | 12 PRs reviewed | 3 contributors | CI/CD pipeline", size=12, color=TEXT_GREY),
                    ])
                )
            ],
        ),
    )

    # MINING PROJECTS SECTION
    mining_project_section = ft.Container(
        key="mining-projects",
        bgcolor=SECTION_BLUE,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("MINING ENGINEERING PROJECTS", "Version controlled technical work"),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("RMR Stability Simulator", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("MATLAB tool managed via GitHub with automated testing.", color=TEXT_GREY, size=14),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=12,
                                        border_radius=6,
                                        content=ft.Text("GitHub: main | dev branches | CI/CD", font_family="monospace", size=12, color=PRIMARY_BLUE),
                                    ),
                                    ft.TextButton("GitHub Repository", url="https://github.com/zwanelangaboy-blip", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                                ],
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Ventilation Optimizer", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Network simulation with version control and workflows.", color=TEXT_GREY, size=14),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=12,
                                        border_radius=6,
                                        content=ft.Text("GitHub Actions | CodeQL | Security", font_family="monospace", size=12, color=PRIMARY_BLUE),
                                    ),
                                    ft.TextButton("GitHub Repository", url="https://github.com/zwanelangaboy-blip", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                                ],
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    # BLOG SECTION - WITH VIDEO
    blog_section = ft.Container(
        key="blog",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("GITHUB MANAGEMENT INSIGHTS", "Best practices for repository management"),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=22,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Git Flow Best Practices", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Branch management strategies for team collaboration.", color=TEXT_GREY, size=13),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=14,
                                        border_radius=6,
                                        content=ft.Text("main → develop → feature/*", font_family="monospace", size=13, color=PRIMARY_BLUE),
                                    ),
                                    ft.TextButton("Read Guide", icon=ft.Icons.BOOK, url="#", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                                ],
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=22,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("GitHub Actions CI/CD", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Automating testing and deployment workflows.", color=TEXT_GREY, size=13),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=14,
                                        border_radius=6,
                                        content=ft.Text("test.yml | deploy.yml", font_family="monospace", size=13, color=PRIMARY_BLUE),
                                    ),
                                    ft.TextButton("Read Guide", icon=ft.Icons.BOOK, url="#", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                                ],
                            ),
                        ),
                    ],
                ),
                # ── VIDEO SECTION ──
                ft.Container(
                    padding=ft.Padding(0, 30, 0, 0),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Divider(color=BORDER_COLOR, thickness=1),
                            ft.Text("📹 GITHUB MANAGEMENT DEMONSTRATION", size=20, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE, text_align=ft.TextAlign.CENTER),
                            ft.Text("Watch the demonstration of GitHub management workflows and CI/CD pipeline implementation.", size=14, color=TEXT_GREY, text_align=ft.TextAlign.CENTER),
                            ft.Container(
                                padding=20,
                                bgcolor=BG_WHITE,
                                border_radius=12,
                                border=get_uniform_border(2, BORDER_COLOR),
                                content=ftv.Video(
                                    expand=True,
                                    playlist=[ftv.VideoMedia("/video/video.mp4")],
                                    playlist_mode=ftv.PlaylistMode.LOOP,
                                    fill_color=PRIMARY_BLUE,
                                    aspect_ratio=16/9,
                                    volume=100,
                                    autoplay=True,
                                    show_controls=True,
                                    filter_quality=ft.FilterQuality.HIGH,
                                    muted=False,
                                    wakelock=True,
                                ),
                            ),
                            ft.Text("This video showcases repository management, GitHub Actions, and team collaboration workflows.", size=12, color=SUBTEXT_GREY, text_align=ft.TextAlign.CENTER, italic=True),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
                # ── END VIDEO SECTION ──
            ],
        ),
    )

    # LEADERSHIP SECTION
    leadership_section = ft.Container(
        key="experience",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("LEADERSHIP EXPERIENCE", "GitHub management and team leadership"),
                ft.ResponsiveRow(
                    spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("GitHub Manager - OreGuide", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Managed repository for 3 contributors, implemented CI/CD, reduced merge conflicts by 40%.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Mining Society Chair", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Leading 80+ members, managing society GitHub organization.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Open Source Contributor", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Contributing to mining software repositories and documentation.", color=TEXT_GREY, size=13),
                            ])
                        ),
                    ]
                )
            ]
        )
    )

    # CERTIFICATIONS SECTION
    certificate_data = [
        {"title": "MATLAB Onramp", "file": "MATLAB Onramp.jpg"},
        {"title": "Simulink Onramp", "file": "Simulink Onramp.jpg"},
        {"title": "Make and Manipulate Matrices", "file": "Make and Manipulate Matrices.jpg"},
        {"title": "Calculations with Vectors and Matrices", "file": "Calculations with Vectors and Matrices.jpg"},
    ]

    cert_cards = []
    for cert in certificate_data:
        cert_cards.append(create_certificate_card(cert["title"], cert["file"]))

    certification_section = ft.Container(
        key="certificates",
        bgcolor=SECTION_DEEP,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("CERTIFICATIONS", "MathWorks training"),
                ft.Text("4 courses completed - Click to view", size=13, color=SUBTEXT_GREY),
                ft.ResponsiveRow(spacing=20, run_spacing=20, controls=cert_cards),
            ],
        ),
    )

    # GITHUB SECTION
    github_section = ft.Container(
        key="github",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column([
                            ft.Text("GITHUB MANAGEMENT METRICS", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                            ft.Text("Repository statistics and CI/CD performance", size=15, color=TEXT_GREY),
                        ]),
                        ft.TextButton("Visit GitHub", url="https://github.com/zwanelangaboy-blip", style=ft.ButtonStyle(color=ACCENT_BLUE))
                    ]
                ),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Repository Statistics", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                    ft.Row([
                                        ft.Column([
                                            ft.Text("45+", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                            ft.Text("Commits", size=12, color=SUBTEXT_GREY),
                                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                                        ft.Column([
                                            ft.Text("12", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                            ft.Text("Pull Requests", size=12, color=SUBTEXT_GREY),
                                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                                        ft.Column([
                                            ft.Text("3", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                            ft.Text("Contributors", size=12, color=SUBTEXT_GREY),
                                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                                    ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
                                    ft.Divider(),
                                    ft.Text("100% PR acceptance rate | 15min avg review time | 40% fewer conflicts", size=12, color=TEXT_GREY),
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("CI/CD Pipeline", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                    ft.Row([
                                        ft.Column([
                                            ft.Text("2min", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                            ft.Text("Build Time", size=12, color=SUBTEXT_GREY),
                                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                                        ft.Column([
                                            ft.Text("100%", size=28, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                            ft.Text("Pass Rate", size=12, color=SUBTEXT_GREY),
                                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                                    ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
                                    ft.Divider(),
                                    ft.Text("GitHub Actions | Automated testing | Security scanning", size=12, color=TEXT_GREY),
                                ]
                            )
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=SECTION_BLUE,
                    padding=20,
                    border_radius=8,
                    content=ft.Column([
                        ft.Text("Key Achievements", size=16, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_AROUND,
                            controls=[
                                ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("40%", size=24, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("Fewer Conflicts", size=11, color=TEXT_GREY)]),
                                ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("100%", size=24, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("PR Acceptance", size=11, color=TEXT_GREY)]),
                                ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("15min", size=24, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("Review Time", size=11, color=TEXT_GREY)]),
                                ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("95%", size=24, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE), ft.Text("Coverage", size=11, color=TEXT_GREY)]),
                            ]
                        )
                    ])
                )
            ],
        ),
    )

    # CONTACT SECTION
    name_field = ft.TextField(label="Full Name", border_color=PRIMARY_BLUE, focused_border_color=ACCENT_BLUE)
    email_field = ft.TextField(label="Email", border_color=PRIMARY_BLUE, focused_border_color=ACCENT_BLUE)
    message_field = ft.TextField(label="Message", multiline=True, min_lines=4, border_color=PRIMARY_BLUE, focused_border_color=ACCENT_BLUE)

    def handle_submit_message(e):
        if not name_field.value or not email_field.value:
            page.show_snack_bar(ft.SnackBar(content=ft.Text("Please fill out name and email."), bgcolor=ACCENT_BLUE))
        else:
            page.show_snack_bar(ft.SnackBar(content=ft.Text(f"Thanks {name_field.value}! I'll respond about GitHub management."), bgcolor=PRIMARY_BLUE))
            name_field.value = ""
            email_field.value = ""
            message_field.value = ""
            page.update()

    contact_section = ft.Container(
        key="contact",
        bgcolor=BG_WHITE,
        padding=40,
        content=ft.Column([
            create_section_header("LET'S CONNECT", "Discuss GitHub management opportunities"),
            ft.ResponsiveRow(
                spacing=30,
                controls=[
                    ft.Column(
                        col={"sm": 12, "md": 5},
                        spacing=15,
                        controls=[
                            ft.Text("Reach out:", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                            ft.Container(height=5),
                            ft.Row([ft.Text("Location:", size=14, weight=ft.FontWeight.BOLD), ft.Text("Ongwediva, Namibia", color=TEXT_GREY)]),
                            ft.Row([ft.Text("Email:", size=14, weight=ft.FontWeight.BOLD), ft.Text("zwanelangaboy@gmail.com", color=TEXT_GREY)]),
                            ft.Row([ft.Text("Phone:", size=14, weight=ft.FontWeight.BOLD), ft.Text("+264 81 319 9809", color=TEXT_GREY)]),
                            ft.Row([ft.Text("GitHub:", size=14, weight=ft.FontWeight.BOLD), ft.Text("zwanelangaboy-blip", color=ACCENT_BLUE)]),
                        ]
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 7},
                        bgcolor=CARD_BG,
                        padding=30,
                        border_radius=12,
                        border=get_uniform_border(1, BORDER_COLOR),
                        content=ft.Column(
                            spacing=15,
                            controls=[
                                ft.Text("Send a message", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                name_field, email_field, message_field,
                                ft.TextButton(
                                    "Submit",
                                    style=ft.ButtonStyle(bgcolor=PRIMARY_BLUE, color=BG_WHITE, shape=ft.RoundedRectangleBorder(radius=6)),
                                    on_click=handle_submit_message
                                )
                            ]
                        )
                    )
                ]
            )
        ])
    )

    portfolio_pages = {
        "overview": hero_section,
        "skills": skills_section,
        "contribution": contribution_section,
        "timeline": timeline_section,
        "projects": project_section,
        "mining-projects": mining_project_section,
        "blog": blog_section,
        "experience": leadership_section,
        "certificates": certification_section,
        "github": github_section,
        "contact": contact_section,
    }

    page_switcher = ft.AnimatedSwitcher(
        content=build_page_view(hero_section, "overview"),
        duration=220,
        reverse_duration=160,
        switch_in_curve=ft.AnimationCurve.EASE_OUT,
        switch_out_curve=ft.AnimationCurve.EASE_IN,
        transition=ft.AnimatedSwitcherTransition.FADE,
        expand=True,
    )

    def make_nav_button(label, page_key):
        button = ft.TextButton(
            label,
            style=ft.ButtonStyle(
                color=BG_WHITE if page_key == current_page_key["value"] else "#cce0ff",
                overlay_color="#0073e6",
            ),
            on_click=lambda e, target=page_key: navigate_to(target),
        )
        nav_buttons[page_key] = button
        return button

    header_navbar = ft.Container(
        bgcolor=PRIMARY_BLUE,
        padding=ft.Padding(40, 15, 40, 15),
        border=ft.Border(bottom=ft.BorderSide(1, ACCENT_BLUE)),
        shadow=ft.BoxShadow(blur_radius=10, color="#99c2ff", offset=ft.Offset(0, 2)),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row([
                    ft.Container(width=12, height=12, bgcolor=BG_WHITE, border_radius=6),
                    ft.Text("LANGELIHLE ZWANE", weight=ft.FontWeight.BOLD, size=16, color=BG_WHITE, style=ft.TextStyle(letter_spacing=1.1))
                ], spacing=10),
                ft.Row([
                    make_nav_button("Overview", "overview"),
                    make_nav_button("Skills", "skills"),
                    make_nav_button("Contribution", "contribution"),
                    make_nav_button("Timeline", "timeline"),
                    make_nav_button("OreGuide", "projects"),
                    make_nav_button("Mining", "mining-projects"),
                    make_nav_button("Blog", "blog"),
                    make_nav_button("Leadership", "experience"),
                    make_nav_button("Certs", "certificates"),
                    make_nav_button("GitHub", "github"),
                    make_nav_button("Contact", "contact"),
                ], spacing=8, wrap=True)
            ]
        )
    )

    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            controls=[
                header_navbar,
                page_switcher
            ]
        )
    )

if __name__ == "__main__":
    try:
        # Get port from environment variable or use default
        port = int(os.environ.get("PORT", 8551))
        
        # Run the Flet app in web mode for Render
        ft.app(
            target=main,
            host="0.0.0.0",  # Bind to all interfaces for Render
            port=port,
            assets_dir="assets",
            view=ft.AppView.WEB_BROWSER,
            web_renderer=ft.WebRenderer.CANVAS_KIT,  # Use CanvasKit for better performance
        )
    except Exception as e:
        print(f"Error: {e}", flush=True)
        import traceback
        traceback.print_exc()