'use client'

import { motion } from 'framer-motion'
import { Textarea } from '@/components/ui/textarea'

export default function TextareaInput({ value, onChange, placeholder }) {
  const maxChars = 1000
  const charsRemaining = maxChars - value.length

  return (
    <motion.div
      whileHover={{ scale: 1.01 }}
      transition={{ type: 'spring', stiffness: 300 }}
      className="space-y-2"
    >
      <Textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={placeholder}
        maxLength={maxChars}
        className="min-h-[200px] bg-white dark:bg-slate-800 border-slate-200 dark:border-slate-700 focus:border-blue-400 dark:focus:border-blue-600 resize-none text-base"
      />
      <div className="flex justify-between items-center text-xs">
        <span className="text-slate-500 dark:text-slate-400">
          Be specific about features, user flows, and technical requirements
        </span>
        <span className={`font-medium ${
          charsRemaining < 100 
            ? 'text-orange-600 dark:text-orange-400' 
            : 'text-slate-500 dark:text-slate-400'
        }`}>
          {charsRemaining} characters remaining
        </span>
      </div>
    </motion.div>
  )
}
