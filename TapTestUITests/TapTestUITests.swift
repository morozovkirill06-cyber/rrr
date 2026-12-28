import XCTest

final class TapTestUITests: XCTestCase {
    func testEachTapIncrementsCounter() {
        continueAfterFailure = false
        let app = XCUIApplication()
        app.launch()

        let button = app.buttons["tapButton"]
        let counter = app.staticTexts["tapCount"]
        XCTAssertTrue(button.waitForExistence(timeout: 10))
        XCTAssertEqual(button.label, "Тап")
        XCTAssertEqual(counter.label, "0")

        for expected in ["1", "2", "3"] {
            button.tap()
            XCTAssertEqual(counter.label, expected)
        }
    }
}
