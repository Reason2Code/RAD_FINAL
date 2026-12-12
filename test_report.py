import traceback

try:
    from src.presentation.app import report_ctrl
    from src.presentation.reporting_dashboard_view import ReportingDashboardView

    view = ReportingDashboardView(report_ctrl)
    view.build()
    print("BUILD OK")
    view._render_report_content()
    print("RENDER COD OK")
    view._active_tab = "SALES"
    view._content_container.clear()
    view._render_sales_tab(view._build_filter_dto())
    print("RENDER SALES OK")
    view._active_tab = "CAPACITY"
    view._render_report_content()
    print("RENDER CAPACITY OK")
    view._active_tab = "DELIVERY"
    view._render_report_content()
    print("RENDER DELIVERY OK")
except Exception:
    traceback.print_exc()
