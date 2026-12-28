import SwiftUI

@main
struct TapTestApp: App {
    var body: some Scene {
        WindowGroup { ContentView() }
    }
}

struct ContentView: View {
    @State private var count = 0

    var body: some View {
        VStack(spacing: 28) {
            Text("Нажатий")
                .font(.title2)
                .foregroundStyle(.secondary)
            Text(count.formatted())
                .font(.system(size: 80, weight: .bold, design: .rounded))
                .monospacedDigit()
                .accessibilityIdentifier("tapCount")
            Button("Тап") {
                if count < Int.max { count += 1 }
            }
            .font(.title2.bold())
            .frame(width: 220, height: 64)
            .foregroundStyle(.white)
            .background(Color.blue, in: RoundedRectangle(cornerRadius: 22))
            .accessibilityIdentifier("tapButton")
        }
        .padding()
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Color(uiColor: .systemBackground))
    }
}
