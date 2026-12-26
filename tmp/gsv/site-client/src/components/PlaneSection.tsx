import React from 'react';
import { motion } from 'motion/react';

export const PlaneSection: React.FC = () => {
  return (
    <section id="lg-plane" className="relative h-[380px] sm:h-[460px] md:h-[540px] lg:h-[620px] bg-[#0F313A] overflow-hidden flex items-center justify-center">
      {/* Background runway sky */}
      <div className="absolute inset-0 z-0">
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/plan-bg.webp" 
          alt="Runway Backdrop" 
          className="w-full h-full object-cover object-bottom"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-[#0F313A] via-transparent to-transparent" />
      </div>

      {/* Cloud 1 */}
      <motion.div 
        animate={{ x: [-20, 20, -20] }}
        transition={{ duration: 12, repeat: Infinity, ease: 'easeInOut' }}
        className="absolute top-10 left-5 sm:left-20 w-44 sm:w-72 pointer-events-none z-1 opacity-80"
      >
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/cloud1.webp" 
          alt="Cloud" 
          className="w-full h-auto"
        />
      </motion.div>

      {/* Cloud 2 */}
      <motion.div 
        animate={{ x: [30, -30, 30] }}
        transition={{ duration: 16, repeat: Infinity, ease: 'easeInOut' }}
        className="absolute top-20 right-10 sm:right-32 w-56 sm:w-96 pointer-events-none z-1 opacity-70"
      >
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/cloud2.webp" 
          alt="Cloud" 
          className="w-full h-auto"
        />
      </motion.div>

      {/* Cloud 3 */}
      <motion.div 
        animate={{ x: [-15, 25, -15] }}
        transition={{ duration: 10, repeat: Infinity, ease: 'easeInOut' }}
        className="absolute bottom-16 left-1/4 w-40 sm:w-64 pointer-events-none z-1 opacity-90"
      >
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/cloud3.webp" 
          alt="Cloud" 
          className="w-full h-auto"
        />
      </motion.div>

      {/* Airplane with dynamic flight animation */}
      <motion.div 
        initial={{ opacity: 0, scale: 0.6, y: -60 }}
        whileInView={{ opacity: 1, scale: 1, y: 0 }}
        viewport={{ once: false }}
        transition={{ duration: 1.4, ease: [0.16, 1, 0.3, 1] }}
        className="relative z-10 max-w-[85%] sm:max-w-[70%] md:max-w-[60%] lg:max-w-[50%] animate-float"
      >
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/plane.webp" 
          alt="Logistics Air Cargo" 
          className="w-full h-auto filter drop-shadow-[0_30px_35px_rgba(0,0,0,0.45)]"
        />
      </motion.div>
    </section>
  );
};
