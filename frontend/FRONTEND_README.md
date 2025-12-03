# StackPrompt - AI-Powered Prompt Generator Frontend

## 🎨 Overview

A beautiful, modern, and fully responsive frontend for **StackPrompt** - an AI-powered prompt generator that helps developers create tailored prompts for their tech stack.

## ✨ Features

### Design & UX
- **Glassmorphism Effects**: Beautiful glass-panel cards with backdrop blur
- **Gradient Backgrounds**: Smooth gradient transitions
- **Smooth Animations**: Framer Motion powered micro-animations
- **Dark Mode Support**: Complete light/dark theme with smooth transitions
- **Fully Responsive**: Perfect on mobile, tablet, and desktop devices
- **Apple-like Minimal UI**: Clean, professional, and modern design

### Core Functionality
1. **Tech Stack Selection**
   - Frontend: React, Next.js, Vue.js, Angular, Svelte
   - Backend: Node.js, Python (Flask/Django), Ruby on Rails, Go, Java Spring Boot
   - Database: PostgreSQL, MongoDB, MySQL, Redis, Firebase, Supabase

2. **Project Requirements Input**
   - Large textarea with character counter (1000 chars max)
   - Real-time character tracking
   - Helpful placeholder examples

3. **Generate Button**
   - Disabled state when form is incomplete
   - Loading state with spinner animation
   - Beautiful gradient styling with hover effects

4. **Output Cards** (Structure ready for backend integration)
   - Frontend Prompt card
   - Backend Prompt card
   - Database Prompt card
   - Each with copy-to-clipboard functionality
   - Scrollable content areas
   - Skeleton loaders during generation

## 🛠 Tech Stack

- **Next.js 14** - App Router
- **React 18** - UI Library
- **TailwindCSS** - Utility-first styling
- **ShadCN UI** - Component library
- **Framer Motion** - Animations
- **Lucide React** - Icons
- **next-themes** - Dark mode support

## 📁 Project Structure

```
/app
├── app/
│   ├── page.js              # Main application page
│   ├── layout.js            # Root layout with theme provider
│   └── globals.css          # Global styles and design tokens
├── components/
│   ├── Header.jsx           # Top navigation with logo and theme toggle
│   ├── TechSelector.jsx     # Dropdown selector for tech choices
│   ├── TextareaInput.jsx    # Project requirements input
│   ├── GenerateButton.jsx   # Main CTA button
│   ├── PromptCard.jsx       # Output display cards
│   ├── Footer.jsx           # Footer component
│   ├── ThemeToggle.jsx      # Dark/light mode switch
│   └── theme-provider.jsx   # Theme context provider
└── package.json
```

## 🎯 Key Components

### Header
- Gradient logo with icon
- App name and subtitle
- Theme toggle button

### TechSelector
- Custom select dropdowns using ShadCN
- Hover animations
- Clean validation states

### TextareaInput
- Auto-resize textarea
- Character counter with color warnings
- Helper text guidance

### GenerateButton
- Gradient background
- Icon animations
- Loading states with spinner
- Disabled state handling

### PromptCard
- Glassmorphism design
- Gradient accent bars
- Scrollable content area
- Copy-to-clipboard button
- Skeleton loading states

## 🔗 API Integration (Ready)

The frontend is ready to connect to a backend API:

**Endpoint**: `POST /api/generate`

**Request Body**:
```json
{
  "frontend": "nextjs",
  "backend": "nodejs",
  "database": "mongodb",
  "requirements": "Build a chat app with real-time messaging..."
}
```

**Expected Response**:
```json
{
  "prompts": {
    "frontend": "Frontend prompt content...",
    "backend": "Backend prompt content...",
    "database": "Database prompt content..."
  }
}
```

## 🎨 Design System

### Colors
- **Primary**: Blue to Indigo gradient
- **Accent**: Various gradients for different cards
- **Background**: Light mode (Slate 50 → Blue 50 → Indigo 50)
- **Dark Mode**: (Slate 950 → Blue 950 → Indigo 950)

### Spacing
- Consistent 8px grid system
- Generous padding and margins
- Proper visual hierarchy

### Typography
- Inter font family (loaded via Next.js)
- Clear font size scale
- Proper font weights for emphasis

## 🚀 Running the Application

```bash
# Install dependencies
yarn install

# Run development server
yarn dev

# Build for production
yarn build

# Start production server
yarn start
```

Visit: `http://localhost:3000`

## 📱 Responsive Breakpoints

- **Mobile**: < 768px (single column layout)
- **Tablet**: 768px - 1024px
- **Desktop**: > 1024px (multi-column layout)

## 🎭 State Management

Uses React hooks for local state:
- `selectedFrontend` - Current frontend selection
- `selectedBackend` - Current backend selection
- `selectedDatabase` - Current database selection
- `userRequirements` - Project description text
- `generatedPrompts` - API response data
- `loading` - Generation loading state

## ✅ Form Validation

- All fields must be filled to enable generate button
- Character limit enforcement (1000 chars)
- Visual feedback for completion status

## 🎨 Animation Details

- **Page load**: Staggered fade-in animations
- **Hover states**: Scale transforms on cards
- **Button press**: Scale down effect
- **Loading**: Spinner rotation
- **Theme toggle**: Smooth icon transitions

## 🌙 Dark Mode

- Automatic system preference detection
- Manual toggle button
- Smooth theme transitions
- Persistent theme selection (localStorage)

## 📋 Future Backend Integration Needs

To make the app fully functional, you'll need:

1. **Backend API Route** (`/api/generate`)
2. **AI/LLM Integration** (OpenAI, Claude, Gemini, etc.)
3. **Prompt Engineering Logic** to generate contextual prompts
4. **Error Handling** for API failures
5. **Rate Limiting** (optional)

## 🎉 What's Working

✅ Beautiful, responsive UI  
✅ Dark/Light mode toggle  
✅ Tech stack selection  
✅ Requirements input with validation  
✅ Form state management  
✅ Button states (disabled/loading)  
✅ API call structure  
✅ Toast notifications  
✅ Copy-to-clipboard functionality  
✅ Skeleton loaders  
✅ Mobile responsiveness  
✅ Smooth animations throughout  

## 📝 Notes

- Backend API is **not implemented** - frontend will show errors when clicking "Generate"
- All UI components are production-ready
- Code is clean, modular, and well-commented
- Follows Next.js 14 best practices
- Uses ShadCN components properly

---

**Built with ❤️ using Next.js, TailwindCSS & ShadCN UI**
