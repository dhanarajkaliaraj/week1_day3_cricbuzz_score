
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(
        "https://www.cricbuzz.com/cricket-match/live-scores/recent-matches",
        wait_until="domcontentloaded",
        timeout=60000
    )

    page.wait_for_timeout(5000)

    # Locate first match score container
    score_container = page.locator(
        "div.flex.flex-col.gap-3.my-2"
    ).first

    # Get team names
    teams = score_container.locator(
        "span.hidden.tb\\:block"
    )

    # Get scores
    scores = score_container.locator(
        "span.w-1\\/2"
    )

    print("\n========== FIRST MATCH SCORE ==========\n")

    for i in range(teams.count()):
        team_name = teams.nth(i).inner_text()
        team_score = scores.nth(i).inner_text()

        print(f"{team_name}: {team_score}")

    page.screenshot(path="score.png")

    browser.close()
