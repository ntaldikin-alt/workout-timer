# workout-timer
Workout timer (Stopwatch, AMRAP, Tabata) als iPad-webapp

## iPad/iPhone-app (ios/)

Native wrapper (SwiftUI + WKWebView) rond dezelfde timer, volledig offline.

1. `python3 ios/make_web.py` kopieert `index.html` + logo naar de app-bundel.
2. `cd ios && xcodegen` maakt `EnergyTimer.xcodeproj`.
3. Open in Xcode, kies je team bij Signing en installeer op de iPad.
