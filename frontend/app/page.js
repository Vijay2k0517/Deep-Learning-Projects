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
  { value: 'React', label: 'React' },
  { value: 'Vue.js', label: 'Vue.js' },
  { value: 'Angular', label: 'Angular' },
  { value: 'Next.js', label: 'Next.js' },
  { value: 'Svelte', label: 'Svelte' },
  { value: 'Nuxt.js', label: 'Nuxt.js' },
  { value: 'Remix', label: 'Remix' },
  { value: 'Solid.js', label: 'Solid.js' },
]

const backendOptions = [
  { value: 'FastAPI', label: 'FastAPI' },
  { value: 'Express.js', label: 'Express.js' },
  { value: 'NestJS', label: 'NestJS' },
  { value: 'Django', label: 'Django' },
  { value: 'Flask', label: 'Flask' },
  { value: 'Spring Boot', label: 'Spring Boot' },
  { value: 'Ruby on Rails', label: 'Ruby on Rails' },
  { value: 'Laravel', label: 'Laravel' },
]

const databaseOptions = [
  { value: 'PostgreSQL', label: 'PostgreSQL' },
  { value: 'MongoDB', label: 'MongoDB' },
  { value: 'MySQL', label: 'MySQL' },
  { value: 'SQLite', label: 'SQLite' },
  { value: 'Redis', label: 'Redis' },
  { value: 'Cassandra', label: 'Cassandra' },
  { value: 'DynamoDB', label: 'DynamoDB' },
  { value: 'Firebase', label: 'Firebase' },
]

export default function Home() {
  const [selectedFrontend, setSelectedFrontend] = useState('')
  const [selectedBackend, setSelectedBackend] = useState('')
  const [selectedDatabase, setSelectedDatabase] = useState('')
  const [userRequirements, setUserRequirements] = useState('')
  const [generatedPrompts, setGeneratedPrompts] = useState(null)
  const [loading, setLoading] = useState(false)
  const [promptType, setPromptType] = useState('separate') // 'separate' or 'fullstack'
  const { toast } = useToast()

  const isFormValid = selectedFrontend && selectedBackend && selectedDatabase && userRequirements.trim()

  const handleGenerate = async () => {
    if (!isFormValid) return

    setLoading(true)
    setGeneratedPrompts(null)

    try {
      const endpoint = promptType === 'fullstack' ? '/api/generate-full-stack' : '/api/generate'
      
      const response = await fetch(endpoint, {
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

      const result = await response.json()
      
      // Map backend response to frontend format
      if (result.success && result.data) {
        if (promptType === 'fullstack') {
          setGeneratedPrompts({
            frontend: result.data.frontendPrompt,
            backend: result.data.backendPrompt,
            fullstack: result.data.fullStackPrompt,
          })
        } else {
          setGeneratedPrompts({
            frontend: result.data.frontendPrompt,
            backend: result.data.backendPrompt,
            database: result.data.databasePrompt,
          })
        }
      }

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
            
            {/* Prompt Type Selection */}
            <div className="mt-6 pt-6 border-t border-slate-200 dark:border-slate-700">
              <label className="text-sm font-medium text-slate-700 dark:text-slate-300 mb-3 block">
                Prompt Type
              </label>
              <div className="grid grid-cols-2 gap-4">
                <button
                  onClick={() => setPromptType('separate')}
                  className={`p-4 rounded-xl border-2 transition-all ${
                    promptType === 'separate'
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-950/30'
                      : 'border-slate-200 dark:border-slate-700 hover:border-slate-300 dark:hover:border-slate-600'
                  }`}
                >
                  <div className="text-left">
                    <div className="font-semibold text-slate-900 dark:text-slate-100 mb-1">Separate Prompts</div>
                    <div className="text-xs text-slate-600 dark:text-slate-400">Frontend, Backend, Database</div>
                  </div>
                </button>
                <button
                  onClick={() => setPromptType('fullstack')}
                  className={`p-4 rounded-xl border-2 transition-all ${
                    promptType === 'fullstack'
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-950/30'
                      : 'border-slate-200 dark:border-slate-700 hover:border-slate-300 dark:hover:border-slate-600'
                  }`}
                >
                  <div className="text-left">
                    <div className="font-semibold text-slate-900 dark:text-slate-100 mb-1">Full-Stack</div>
                    <div className="text-xs text-slate-600 dark:text-slate-400">Complete end-to-end guide</div>
                  </div>
                </button>
              </div>
            </div>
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
                title={promptType === 'fullstack' ? 'Frontend Implementation' : 'Frontend Prompt'}
                content={generatedPrompts?.frontend || ''}
                loading={loading}
                gradient="from-blue-500 to-cyan-500"
              />
              <PromptCard
                title={promptType === 'fullstack' ? 'Backend + Database' : 'Backend Prompt'}
                content={generatedPrompts?.backend || ''}
                loading={loading}
                gradient="from-indigo-500 to-purple-500"
              />
              {promptType === 'fullstack' ? (
                <PromptCard
                  title="Full-Stack End-to-End"
                  content={generatedPrompts?.fullstack || ''}
                  loading={loading}
                  gradient="from-purple-500 to-pink-500"
                />
              ) : (
                <PromptCard
                  title="Database Prompt"
                  content={generatedPrompts?.database || ''}
                  loading={loading}
                  gradient="from-purple-500 to-pink-500"
                />
              )}
            </div>
          </motion.div>
        )}
      </main>

      <Footer />
    </div>
  )
}
