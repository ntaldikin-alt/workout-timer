import SwiftUI
import AVFoundation

@main
struct EnergyTimerApp: App {
    init() {
        // Beeps play even with the silent switch on, and mix with gym music instead of stopping it.
        try? AVAudioSession.sharedInstance().setCategory(.playback, options: [.mixWithOthers])
        try? AVAudioSession.sharedInstance().setActive(true)
    }

    var body: some Scene {
        WindowGroup {
            TimerWebView()
                .ignoresSafeArea()
                .background(Color(red: 0x23/255, green: 0x24/255, blue: 0x27/255))
                .statusBarHidden(true)
                .persistentSystemOverlays(.hidden)
                .onAppear { UIApplication.shared.isIdleTimerDisabled = true }
        }
    }
}
