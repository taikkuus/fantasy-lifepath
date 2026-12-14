"""Retire through the UI with complete journals for the responsive benefit scenes."""
import json

from playwright.sync_api import expect

from app import soc2_service as service
from app.soc2_worker import action_die
from tests.soc2_browser_smoke import browser_document
from tests.soc2_persistence_smoke import button, heading
from tests.soc2_worker_paths import Lifepath, command_with_faces, normalized


def native(operation, body):
    return normalized(service.process(operation, body, dice_for=action_die))


def retirement_fixtures():
    rogue = Lifepath(native, {}, "goblin", nonhuman_human_careers=True,
                     switching=True, switch_penalty="none")
    scores = [5, 6, 7, 8, 9, 10]
    rogue.act("assign", scores=scores)
    rogue.act("enter", value="Rogue")
    rogue.act("service", value="Deception")
    rogue.act("train", value="Archery")
    rogue.act("train", value="Liaison")
    rogue.act("event", 2, 2)
    rogue.act("resolve", value="Join")
    rogue.act("resolve", value="INT")
    rogue.act("roll_step", 5, 5)
    rogue.act("acknowledge")
    rogue.act("continue")
    rogue.act("train", value="Riding")
    rogue.act("train", value="Melee")
    rogue.act("event", 6, 6)
    rogue.act("acknowledge")
    rogue.act("switch", value="Goblin")
    rogue.act("switch_service", value="Animals")
    rogue.act("train", value="Animals")
    rogue.act("raise_stat", value="END")
    rogue.act("event", 2, 2)
    rogue.act("acknowledge")
    assert rogue.view["career_balances"] == {"rogue": 4, "goblin": 1}
    assert rogue.state["career_bonuses"] == {"rogue": 1}

    commoner = Lifepath(native, {}, "human")
    commoner.act("assign", scores=scores)
    commoner.act("background", value=commoner.view["actions"]["background"][0])
    commoner.act("enter", value="Commoner")
    commoner.act("service", value="Craft")
    commoner.act("train", value="Animals")
    commoner.act("train", value="Steward")
    commoner.act("event", 6, 6)
    commoner.act("acknowledge")

    training = Lifepath(native, {}, "goblin", training="roll")
    training.act("assign", scores=scores)
    return rogue.save, commoner.save, training.save


def check_layout(page, scene):
    problems = page.evaluate("""() => {
      const width = document.documentElement.clientWidth;
      const problems = [];
      for (const root of [document.documentElement, document.body, document.querySelector('.stage')]) {
        if (root.scrollWidth > root.clientWidth + 1) {
          problems.push(root.tagName + ' scroll width ' + root.scrollWidth);
        }
      }
      const selector = '.save-controls :is(label, select, input), ' +
        '#controls :is(.benefit-details, .benefit-pools, table, .choice-form, fieldset, button, input)';
      for (const node of document.querySelectorAll(selector)) {
        const box = node.getBoundingClientRect();
        if (!box.width || !box.height) continue;
        const parent = node.parentElement.getBoundingClientRect();
        if (box.left < Math.max(0, parent.left) - 1 || box.right > Math.min(width, parent.right) + 1) {
          problems.push(node.tagName + ' ' + node.textContent.trim().slice(0, 45) +
            ' ends at ' + Math.round(box.right) + ' outside parent or viewport');
        }
      }
      for (const head of document.querySelectorAll('#benefit-details th:first-child, .service-table th:first-child')) {
        const text = document.createRange();
        text.selectNodeContents(head);
        if (text.getClientRects().length !== 1) problems.push('Wrapped heading: ' + head.textContent);
      }
      return problems;
    }""")
    assert not problems, (page.viewport_size["width"], scene, problems)


def load_character(page, save, phase):
    control = page.locator("#import-character")
    expect(control).to_be_enabled()
    control.set_input_files({
        "name": "retirement-fixture.json", "mimeType": "application/json",
        "buffer": json.dumps(save).encode("utf-8"),
    })
    heading(page, phase)


def enter_retirement(page, save):
    load_character(page, save, "Term complete")
    button(page, "Retire").click()
    heading(page, "Spend retirement benefits")
    check_layout(page, "retirement menu")


def open_benefit(page, mode):
    page.locator(f'[data-benefit-mode="{mode}"]').click()
    expect(page.locator("#benefit-details")).to_be_visible()
    check_layout(page, mode)
    return page.locator("#benefit-details")


def cancel(page):
    button(page, "Cancel benefit choice").click()
    expect(page.locator("#benefit-details")).to_have_count(0)
    check_layout(page, "cancelled benefit")


def acknowledge(page):
    heading(page, "Benefit reward")
    check_layout(page, "benefit result")
    button(page, "Acknowledge reward").click()
    heading(page, "Spend retirement benefits")
    check_layout(page, "returned to retirement")


def roll(page, mode, face, *, bonus=False):
    save = browser_document(page)
    command = command_with_faces(save, {"kind": mode, "use_bonus": bonus}, (face,))
    # The same production dice derivation runs in the worker. Control only the next command ID.
    page.evaluate("""id => {
      const original = window.actionId;
      window.actionId = () => {
        window.actionId = original;
        return id;
      };
    }""", command["action_id"])
    reward = "material benefit" if mode == "material" else "gold"
    button(page, f"Confirm: Roll {reward}").click()
    heading(page, "Benefit reward")
    check_layout(page, f"{mode} roll result")
    receipt = browser_document(page)["journal"][-1]
    assert receipt["dice"] == [face] and receipt["command"]["action"]["use_bonus"] == bonus


def verify_rogue(page, save, screenshots):
    enter_retirement(page, save)
    pools = page.get_by_role("group", name="Retirement benefit pools")

    def pool(name):
        pools.get_by_role("button", name=name).click()
        expect(page.locator("#controls > h3")).to_have_text(f"Spend from {name}")
        expect(page.locator("#benefit-details")).to_have_count(0)
        check_layout(page, f"{name} pool")

    pool("Rogue")
    panel = open_benefit(page, "material")
    descriptions = panel.locator("td:nth-child(2) > div")
    assert descriptions.count() > 0
    assert descriptions.evaluate_all(
        "nodes => nodes.every(node => getComputedStyle(node).whiteSpace === 'normal')"
    )
    if page.viewport_size["width"] <= 430:
        assert descriptions.evaluate_all("""nodes => nodes.some(node =>
          node.getBoundingClientRect().height > parseFloat(getComputedStyle(node).lineHeight))""")
    bonus = panel.get_by_role("checkbox", name="Use +1 bonus", exact=False)
    bonus.check()
    check_layout(page, "material bonus selected")
    if screenshots and page.viewport_size["width"] == 390:
        screenshots.mkdir(parents=True, exist_ok=True)
        panel.evaluate("node => node.scrollIntoView({block: 'start'})")
        page.screenshot(path=screenshots / "retirement-material-390.png", animations="disabled")

    gold = open_benefit(page, "gold")
    expect(gold.get_by_role("columnheader", name="Gold")).to_be_visible()
    gold_bonus = gold.get_by_role("checkbox")
    expect(gold_bonus).not_to_be_checked()
    gold_bonus.check()
    check_layout(page, "gold bonus selected")
    gold_bonus.uncheck()
    open_benefit(page, "material")
    expect(bonus).to_be_checked()
    cancel(page)
    open_benefit(page, "gold")
    cancel(page)

    exchange = open_benefit(page, "exchange")
    choose = exchange.get_by_role("button", name="Exchange benefit for a skill", exact=True)
    expect(choose).to_be_disabled()
    exchange.get_by_role("radio", name="Athletics", exact=True).check()
    check_layout(page, "skill exchange selected")
    cancel(page)
    open_benefit(page, "exchange").get_by_role("radio", name="Athletics", exact=True).check()
    choose.click()
    acknowledge(page)

    package = open_benefit(page, "package")
    expect(package).to_contain_text("Wineskin with rare wine")
    pool("Goblin")
    allowance = open_benefit(page, "package")
    expect(allowance.get_by_role("heading", name="Starting equipment allowance", exact=True)).to_be_visible()
    expect(allowance).to_contain_text("referee-approved starting equipment")
    cancel(page)
    open_benefit(page, "package")
    button(page, "Confirm: Claim starting equipment allowance").click()
    acknowledge(page)

    pool("Rogue")
    open_benefit(page, "package")
    button(page, "Confirm: Buy equipment package").click()
    acknowledge(page)

    open_benefit(page, "material")
    bonus.check()
    roll(page, "material", 5, bonus=True)
    expect(page.get_by_role("region", name="Benefit reward")).to_contain_text("Magic Item")
    acknowledge(page)

    open_benefit(page, "gold")
    roll(page, "gold", 5)
    button(page, "Acknowledge reward").click()
    heading(page, "Finalize your character")
    check_layout(page, "after final benefit")


def verify_hound(page, save):
    enter_retirement(page, save)
    open_benefit(page, "material")
    roll(page, "material", 2)
    expect(page.locator("#explanation")).to_contain_text("Choose a hound")
    page.get_by_role("radio", name="Hunting dog", exact=True).check()
    check_layout(page, "extra reward choice selected")
    button(page, "Confirm choice").click()
    acknowledge(page)


def verify_career_tables(page, save):
    load_character(page, save, "Choose a career")
    page.locator(".career-grid").get_by_role("button", name="Goblin", exact=False).click()
    expect(page.locator(".career-preview table")).to_have_count(2)
    check_layout(page, "career training and retirement previews")
    button(page, "Confirm career").click()
    expect(page.locator(".service-table")).to_be_visible()
    check_layout(page, "rolled Service skill table")


def exercise_retirement_layout(browser, app, screenshots):
    rogue, commoner, training = retirement_fixtures()
    for width in (320, 360, 390, 430, 1280):
        page = browser.new_page(viewport={"width": width, "height": 900})
        try:
            response = page.goto(app)
            assert response and response.ok
            page.evaluate("() => fantasyRules.connect()")
            verify_rogue(page, rogue, screenshots)
            verify_hound(page, commoner)
            verify_career_tables(page, training)
            print(f"{browser.browser_type.name}: retirement selections and career tables fit at {width}px", flush=True)
        finally:
            page.context.close()
