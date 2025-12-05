# StackPrompt Frontend

Modern, responsive Next.js frontend for the StackPrompt AI-powered prompt generator.

## ✨ Features

- 🎨 Beautiful glassmorphism UI with dark mode
- 🤖 AI-powered prompt generation
- 📱 Fully responsive design
- ⚡ Two prompt modes:
  - **Separate Prompts**: Frontend, Backend, Database
  - **Full-Stack**: Complete end-to-end implementation guide
- 🎯 Tech stack selection for Frontend, Backend, Database
- 📋 One-click copy to clipboard
- 🌙 Dark/Light theme toggle

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ (or compatible runtime)
- Running backend server at `http://localhost:8000`

### Installation

1. Install dependencies:

```bash
npm install
# or
yarn install
```

2. Set up environment variables:

```bash
cp .env.example .env
```

Edit `.env`:
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

3. Run the development server:

```bash
npm run dev
# or
yarn dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser

## 🏗️ Architecture

### Simple Proxy Setup
The frontend uses Next.js API routes (`app/api/[[...path]]/route.js`) to proxy all requests to the FastAPI backend. No database connection needed on the frontend side.

### Project Structure
```
frontend/
├── app/
│   ├── page.js              # Main UI page
│   ├── layout.js            # Root layout
│   ├── globals.css          # Global styles
│   └── api/
│       └── [[...path]]/
│           └── route.js     # API proxy to backend
├── components/
│   ├── Header.jsx           # App header
│   ├── Footer.jsx           # App footer
│   ├── TechSelector.jsx     # Tech selection dropdowns
│   ├── TextareaInput.jsx    # Requirements input
│   ├── GenerateButton.jsx   # Generate button
│   ├── PromptCard.jsx       # Output prompt cards
│   └── ui/                  # ShadCN UI components
└── package.json
```

## 🎯 Usage

1. **Select Your Tech Stack**
   - Choose Frontend (React, Vue.js, Next.js, etc.)
   - Choose Backend (FastAPI, Express.js, Django, etc.)
   - Choose Database (PostgreSQL, MongoDB, MySQL, etc.)

2. **Describe Your Project**
   - Enter your project requirements (min 20 characters)
   - Be specific about features you need

3. **Choose Prompt Type**
   - **Separate Prompts**: Get individual prompts for frontend, backend, and database
   - **Full-Stack**: Get comprehensive end-to-end implementation guide

4. **Generate**
   - Click "Generate Prompts" button
   - Wait for AI to generate your prompts
   - Copy prompts to clipboard with one click

## 🔧 Configuration

### Backend URL
Configure the backend API URL in `.env`:
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

For production, update to your deployed backend URL.

## 🎨 Tech Stack

- **Next.js 14** - React framework with App Router
- **React 18** - UI library
- **TailwindCSS** - Styling
- **ShadCN UI** - Component library
- **Framer Motion** - Animations
- **Lucide React** - Icons
- **next-themes** - Dark mode

## 📝 Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server

## 🌐 Deployment

### Vercel (Recommended)
1. Push code to GitHub
2. Import project in Vercel
3. Set environment variables:
   - `NEXT_PUBLIC_BACKEND_URL`: Your backend API URL
4. Deploy

### Other Platforms
Build and deploy the static files:
```bash
npm run build
npm run start
```

## 🔗 API Integration

The frontend communicates with the backend through these endpoints:

- `GET /api/tech-stacks` - Get available tech options
- `POST /api/generate` - Generate separate prompts
- `POST /api/generate-full-stack` - Generate full-stack prompts

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

MIT
