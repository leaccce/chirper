# Chirper 🐦

A robust, full-stack social media application built with **Django**, featuring a custom authentication flow, rich media handling, and a modern **Glassmorphism** UI.

## 📖 About The Project

Chirper is a Twitter/X-style social feed designed to demonstrate advanced Django patterns. Unlike basic tutorials, this project implements production-ready concepts such as the **PRG (Post/Redirect/Get)** pattern for form handling, **Custom User Models** for scalability, and **Session Security** to prevent unauthorized access.

The frontend uses **vanilla CSS** with a custom design system based on translucent "glass" panels, offering a responsive experience without relying on heavy frameworks like Bootstrap or Tailwind.

## ✨ Key Features

### 🔐 Authentication & Security
- **Custom User Model**: Extends `AbstractUser` to support bio, profile_picture, and future fields natively.
- **Unified Auth Interface**: Tabbed Login/Signup view with JavaScript-free fallback capability.
- **Smart Redirection**:
  - PRG Pattern: Eliminates "Confirm Form Resubmission" warnings on refresh.
  - Session Guard: Redirects logged-in users away from auth pages and prevents back-button access to protected content after logout.
- **CSRF Protection**: Configured for both local development and cloud environments (GitHub Codespaces/Replit).

### 📱 Dynamic Feed
- **Multimedia Support**: Users can create posts with text and upload images via a hidden, styled file input.
- **Live Feedback**: Integrated Django Messages Framework provides instant, disappearing alerts.
- **Chronological Stream**: Newest posts appear first, rendered via a clean card layout.
- **Smart Validation**: Prevents empty posts and validates image file types server-side.

### 🎨 UI/UX Design
- **Glassmorphism Aesthetic**: Uses `backdrop-filter: blur()`, semi-transparent backgrounds, and gradients.
- **Responsive Layout**:
  - Desktop: 3-column layout (Nav | Feed | Widgets)
  - Mobile: Collapsible sidebar and optimized touch targets
- **Interactive Elements**: JavaScript-enhanced file inputs that show previews before posting.

## 🛠️ Tech Stack

| Component   | Technology                          |
|-------------|-------------------------------------|
| Backend     | Python, Django 4.x                  |
| Database    | SQLite (Dev) / PostgreSQL (Ready)   |
| Frontend    | HTML5, CSS3 (Custom Variables), JavaScript |
| Media       | Pillow (Image Processing)           |
| Icons       | FontAwesome 6                       |

## 🚀 Getting Started

Follow these steps to set up the project locally.

### Prerequisites
- Python 3.8 or higher
- pip (Python Package Installer)

### Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/chirper.git
   cd chirper
