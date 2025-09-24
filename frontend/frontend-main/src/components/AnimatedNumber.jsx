import { motion, useMotionValue, useTransform, animate } from 'framer-motion'
import { useEffect } from 'react'

export default function AnimatedNumber({ value, decimals = 0 }) {
  console.log('AnimatedNumber received value:', value, 'decimals:', decimals);

  const count = useMotionValue(0)
  const rounded = useTransform(count, latest => {
    return latest.toFixed(decimals)
  })

  useEffect(() => {
    if (value && !isNaN(value)) {
      console.log('Animating to value:', value);
      const controls = animate(count, value, {
        duration: 1.5,
        ease: "easeOut"
      })
      return controls.stop
    } else {
      console.log('Invalid value for animation:', value);
    }
  }, [value, count])

  return <motion.span>{rounded}</motion.span>
}