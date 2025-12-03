'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import Header from '@/components/Header'
import TechSelector from '@/components/TechSelector'
import TextareaInput from '@/components/TextareaInput'
import GenerateButton from '@/components/GenerateButton'
import PromptCard from '@/components/PromptCard'
import Footer from '@/components/Footer'
import { Sparkles } from 'lucide-react'
import { useToast } from '@/hooks/use-toast'

const frontendOptions = [
  { value: 'react', label: 'React' },
  { value: 'nextjs', label: 'Next.js' },
  { value: 'vue', label: 'Vue.js' },
  { value: 'angular', label: 'Angular' },
  { value: 'svelte', label: 'Svelte' },
]

const backendOptions = [
  { value: 'nodejs', label: 'Node.js + Express' },
  { value: 'python-flask', label: 'Python + Flask' },
  { value: 'python-django', label: 'Python + Django' },
  { value: 'ruby-rails', label: 'Ruby on Rails' },
  { value: 'golang', label: 'Go' },
  { value: 'java-spring', label: 'Java + Spring Boot' },
]

const databaseOptions = [
  { value: 'postgresql', label: 'PostgreSQL' },
  { value: 'mongodb', label: 'MongoDB' },
  { value: 'mysql', label: 'MySQL' },
  { value: 'redis', label: 'Redis' },
  { value: 'firebase', label: 'Firebase' },
  { value: 'supabase', label: 'Supabase' },
]

export default function Home() {
  const [selectedFrontend, setSelectedFrontend] = useState('')
  const [selectedBackend, setSelectedBackend] = useState('')
  const [selectedDatabase, setSelectedDatabase] = useState('')
  const [userRequirements, setUserRequirements] = useState('')
  const [generatedPrompts, setGeneratedPrompts] = useState(null)
  const [loading, setLoading] = useState(false)
  const { toast } = useToast()

  const isFormValid = selectedFrontend && selectedBackend && selectedDatabase && userRequirements.trim()

  const handleGenerate = async () => {
    if (!isFormValid) return

    setLoading(true)
    setGeneratedPrompts(null)

    try {
      const response = await fetch('/api/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          frontend: selectedFrontend,
          backend: selectedBackend,
          database: selectedDatabase,
          requirements: userRequirements,
        }),
      })

      if (!response.ok) {
        throw new Error('Failed to generate prompts')
      }

      const data = await response.json()
      setGeneratedPrompts(data.prompts)

      toast({
        title: 'Success!',
        description: 'Your prompts have been generated.',
      })
    } catch (error) {
      console.error('Error:', error)
      toast({
        title: 'Error',
        description: 'Failed to generate prompts. Please try again.',
        variant: 'destructive',
      })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50 dark:from-slate-950 dark:via-blue-950 dark:to-indigo-950">
      <Header />

      <main className="container mx-auto px-4 py-12 max-w-6xl">
        {/* Hero Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="text-center mb-16"
        >
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-gradient-to-r from-blue-500/10 to-indigo-500/10 border border-blue-500/20 mb-6">
            <Sparkles className="w-4 h-4 text-blue-600 dark:text-blue-400" />
            <span className="text-sm font-medium text-blue-600 dark:text-blue-400">AI-Powered Prompt Generator</span>
          </div>
          <h1 className="text-5xl md:text-6xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-slate-900 via-blue-800 to-indigo-900 dark:from-slate-100 dark:via-blue-200 dark:to-indigo-100 mb-4">
            Generate Perfect Dev Prompts
          </h1>
          <p className="text-lg text-slate-600 dark:text-slate-400 max-w-2xl mx-auto">
            Select your tech stack and describe your project. Get tailored AI prompts for frontend, backend, and database implementation.
          </p>
        </motion.div>

        {/* Tech Stack Selection */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
          className="mb-8"
        >
          <div className="backdrop-blur-xl bg-white/60 dark:bg-slate-900/60 rounded-2xl border border-white/20 dark:border-slate-800/50 shadow-2xl p-8">
            <h2 className="text-2xl font-bold text-slate-900 dark:text-slate-100 mb-6 flex items-center gap-2">
              <span className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-500 to-indigo-500 flex items-center justify-center text-white text-sm font-bold">1</span>
              Select Your Tech Stack
            </h2>
            <div className="grid md:grid-cols-3 gap-6">
              <TechSelector
                label="Frontend"
                options={frontendOptions}
                value={selectedFrontend}
                onChange={setSelectedFrontend}
                placeholder="Choose frontend..."
              />
              <TechSelector
                label="Backend"
                options={backendOptions}
                value={selectedBackend}
                onChange={setSelectedBackend}
                placeholder="Choose backend..."
              />
              <TechSelector
                label="Database"
                options={databaseOptions}
                value={selectedDatabase}
                onChange={setSelectedDatabase}
                placeholder="Choose database..."
              />
            </div>
          </div>
        </motion.div>

        {/* Requirements Input */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.4 }}
          className="mb-8"
        >
          <div className="backdrop-blur-xl bg-white/60 dark:bg-slate-900/60 rounded-2xl border border-white/20 dark:border-slate-800/50 shadow-2xl p-8">
            <h2 className="text-2xl font-bold text-slate-900 dark:text-slate-100 mb-6 flex items-center gap-2">
              <span className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-500 to-indigo-500 flex items-center justify-center text-white text-sm font-bold">2</span>
              Describe Your Project
            </h2>
            <TextareaInput
              value={userRequirements}
              onChange={setUserRequirements}
              placeholder="Example: I need to build a task management app with user authentication, real-time updates, and drag-and-drop functionality..."
            />
          </div>
        </motion.div>

        {/* Generate Button */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.6 }}
          className="mb-12"
        >
          <GenerateButton
            onClick={handleGenerate}
            disabled={!isFormValid}
            loading={loading}
          />
        </motion.div>

        {/* Output Section */}
        {(loading || generatedPrompts) && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="space-y-6"
          >
            <h2 className="text-3xl font-bold text-slate-900 dark:text-slate-100 mb-8 text-center">
              Generated Prompts
            </h2>
            <div className="grid md:grid-cols-1 gap-6">
              <PromptCard
                title="Frontend Prompt"
                content={generatedPrompts?.frontend || ''}
                loading={loading}
                gradient="from-blue-500 to-cyan-500"
              />
              <PromptCard
                title="Backend Prompt"
                content={generatedPrompts?.backend || ''}
                loading={loading}
                gradient="from-indigo-500 to-purple-500"
              />
              <PromptCard
                title="Database Prompt"
                content={generatedPrompts?.database || ''}
                loading={loading}
                gradient="from-purple-500 to-pink-500"
              />
            </div>
          </motion.div>
        )}
      </main>

      <Footer />
    </div>
  )
}
