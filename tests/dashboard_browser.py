"""Browser smoke check against an already running dashboard (Playwright + Edge)."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def main():
    artifacts = Path('tmp/dashboard-browser')
    artifacts.mkdir(parents=True, exist_ok=True)
    errors = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='msedge', headless=True)
        page = browser.new_page(viewport={'width': 1440, 'height': 1000})
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(os.getenv('DASHBOARD_TEST_URL', 'http://127.0.0.1:7860'), wait_until='networkidle')
        page.get_by_role('heading', name='Blockchain & tài sản số', exact=True).wait_for()
        page.screenshot(path=str(artifacts / 'overview.png'), full_page=True)
        for name in ['Dự án', 'Hoạt động mạng', 'DeFi', 'Smart Contract', 'Doanh nghiệp', 'Báo cáo', 'Tra cứu dữ liệu và nguồn']:
            page.get_by_role('tab', name=name, exact=True).click()
            page.wait_for_timeout(500)
            assert page.get_by_role('tabpanel').filter(visible=True).count() == 1
        page.get_by_role('tab', name='Hoạt động mạng', exact=True).click()
        page.get_by_role('radio', name='Năm', exact=True).check()
        page.wait_for_timeout(1500)
        point = page.locator('.scatterlayer .points .point').filter(visible=True).first
        # Plotly's transparent drag layer intentionally covers the marker paths.
        point.hover(force=True)
        page.locator('.hoverlayer .hovertext').first.wait_for()
        page.screenshot(path=str(artifacts / 'network.png'), full_page=True)
        page.get_by_role('tab', name='Dự án', exact=True).click()
        page.locator('.js-plotly-plot').filter(visible=True).first.wait_for()
        page.screenshot(path=str(artifacts / 'projects.png'), full_page=True)
        page.get_by_role('tab', name='DeFi', exact=True).click()
        page.wait_for_timeout(500)
        page.get_by_role('checkbox', name='Solana', exact=True).uncheck()
        page.wait_for_timeout(1000)
        # Filtering C05 must not change the C06 denominator of four networks.
        assert '80.5%' in page.locator('.js-plotly-plot').filter(visible=True).nth(1).inner_text()
        page.screenshot(path=str(artifacts / 'defi.png'), full_page=True)
        page.get_by_role('tab', name='Tra cứu dữ liệu và nguồn', exact=True).click()
        with page.expect_download() as event:
            page.get_by_role('button', name='Tải CSV đang xem', exact=True).filter(visible=True).click()
        event.value.save_as(str(artifacts / 'source-registry.csv'))
        page.get_by_role('tab', name='Báo cáo', exact=True).click()
        page.wait_for_timeout(500)
        images = page.locator('img[src^="data:image/png;base64,"]')
        image_count = images.count()
        assert image_count >= 8
        assert images.evaluate_all('(images) => images.every(img => img.complete && img.naturalWidth > 0)')
        page.screenshot(path=str(artifacts / 'report.png'), full_page=True)
        page.set_viewport_size({'width': 390, 'height': 844})
        page.get_by_role('tab', name='Tổng quan', exact=True).click()
        page.screenshot(path=str(artifacts / 'mobile.png'), full_page=True)
        browser.close()
    assert not errors, errors
    print(json.dumps({'result': 'PASS', 'tabs': 8, 'report_images': image_count,
                      'download': 'source-registry.csv', 'browser_errors': errors, 'artifacts': str(artifacts)}))


if __name__ == '__main__':
    main()
