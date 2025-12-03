'use client'

import { motion } from 'framer-motion'
import { Heart } from 'lucide-react'

export default function Footer() {
  return (
    <motion.footer
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.6, delay: 0.8 }}
      className="border-t border-slate-200/50 dark:border-slate-800/50 backdrop-blur-xl bg-white/50 dark:bg-slate-900/50 mt-20"
    >
      <div className="container mx-auto px-4 py-8">
        <div className="text-center">
          <p className="text-sm text-slate-600 dark:text-slate-400 flex items-center justify-center gap-2">
            Built with
            <Heart className="w-4 h-4 text-red-500 fill-red-500" />
            using Next.js, TailwindCSS & ShadCN UI
          </p>
          <p className="text-xs text-slate-500 dark:text-slate-500 mt-2">
            © 2025 StackPrompt. All rights reserved.
          </p>
        </div>
      </div>
    </motion.footer>
  )
}
