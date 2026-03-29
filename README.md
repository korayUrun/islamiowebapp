# Islamio

Islamio is an iOS app focused on prayer times, Qibla, dhikr, daily Islamic content, prayer tracking, and a calmer day-to-day spiritual routine.

The project is built with SwiftUI and modern Swift Concurrency, and includes a home screen widget for prayer times.

## Highlights

- Prayer times with automatic or manual calculation method selection
- Current location or manual city selection
- Next prayer countdown
- Prayer reminders and notification scheduling
- Home screen widget support
- Qibla finder
- Dhikr counter with daily, weekly, and total statistics
- Prayer completion tracking
- Calendar-based prayer history
- Daily hadith and hadith browsing
- 99 Names of Allah
- Blessed messages
- Islamic calendar and important dates
- Nearby mosque search
- Personal journal
- Premium plans for advanced widget and sharing features

## Tech Stack

- Swift 5.9+
- SwiftUI
- SwiftData
- Observation (`@Observable`)
- Swift Concurrency (`async/await`, `Task`, `@MainActor`)
- WidgetKit
- StoreKit 2
- UserNotifications
- CoreLocation
- MapKit

## Project Structure

```text
Islamio.xcodeproj        Active Xcode project
IslamioApp/             Main application source
Islamio/                Widget extension source
Configuration/          Build configuration files
```

Main app modules inside `IslamioApp/`:

- `App/` app entry and setup
- `Core/` shared services, design system, extensions
- `Data/` persistence, local data, networking
- `Domain/` app models and domain entities
- `Presentation/` SwiftUI screens and view models
- `Resources/` localized strings and bundled content

## Getting Started

### Requirements

- Xcode 15 or later
- iOS 17+ deployment target

### Open the project

```bash
open Islamio.xcodeproj
```

### Build from terminal

```bash
xcodebuild -project Islamio.xcodeproj -scheme Islamio -configuration Debug -destination 'generic/platform=iOS' CODE_SIGNING_ALLOWED=NO build
```

## Data and Services

- Prayer times are fetched using the AlAdhan API
- Widget data is shared through an App Group bridge
- Prayer tracking and journal data are stored locally with SwiftData
- Notifications are scheduled locally on device
- Premium state is handled with StoreKit 2 and local/shared persistence for app behavior

## Localization

The app currently includes:

- Turkish
- English
- Arabic
- German
- French

## Notes

- `Islamio.xcodeproj` is the active project
- Some legacy files and older naming may still exist in the repository
- The app is designed around iPhone-first SwiftUI flows

## License

This repository is private unless the owner decides otherwise.
