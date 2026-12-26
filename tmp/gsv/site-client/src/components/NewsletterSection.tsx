import React, { useState } from 'react';
import { Send, Check } from 'lucide-react';
import { motion } from 'motion/react';

export const NewsletterSection: React.FC = () => {
  const [email, setEmail] = useState('');
  const [subscribed, setSubscribed] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!email) return;
    setSubscribed(true);
    setTimeout(() => {
      setEmail('');
      setSubscribed(false);
    }, 4000);
  };

  return (
    <section className="relative bg-[#0F313A] py-20 overflow-hidden text-white border-t border-white/10">
      {/* Background container / plane graphics */}
      <div className="absolute inset-0 z-0">
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/nw-bg.webp" 
          alt="Newsletter Backdrop" 
          className="w-full h-full object-cover object-center opacity-30"
        />
        <div className="absolute inset-0 bg-[#0F313A]/80" />
      </div>

      {/* Floating Cargo Jet graphic from original */}
      <motion.div 
        animate={{ y: [-8, 8, -8], x: [-5, 5, -5] }}
        transition={{ duration: 7, repeat: Infinity, ease: 'easeInOut' }}
        className="absolute right-4 lg:right-24 -bottom-10 lg:bottom-0 w-64 lg:w-96 pointer-events-none opacity-40 lg:opacity-75 z-1"
      >
        <img 
          src="https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/plane2.webp" 
          alt="Cargo Jet" 
          className="w-full h-auto drop-shadow-2xl"
        />
      </motion.div>

      <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          {/* Headline */}
          <div className="lg:col-span-7">
            <h3 className="text-2xl sm:text-3xl lg:text-4xl font-black uppercase text-white leading-tight">
              STAY UPDATED: SUBSCRIBE FOR THE LATEST LOGISTICS NEWS.
            </h3>
          </div>

          {/* Form */}
          <div className="lg:col-span-5">
            {subscribed ? (
              <div className="bg-emerald-500/20 border border-emerald-400 text-emerald-300 rounded-2xl p-4 flex items-center gap-3">
                <Check size={20} className="text-emerald-400" />
                <span className="text-sm font-semibold">Thank you for subscribing to Logiver Insights!</span>
              </div>
            ) : (
              <form onSubmit={handleSubmit} className="flex items-center gap-2 bg-white/10 backdrop-blur-md p-2 rounded-2xl border border-white/20">
                <input 
                  type="email" 
                  required
                  placeholder="Enter your email here..."
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="flex-1 bg-transparent px-4 py-3 text-sm text-white placeholder-white/60 focus:outline-none"
                />
                <button
                  type="submit"
                  className="w-12 h-12 rounded-xl bg-[#FAC12E] text-[#0F313A] hover:bg-white flex items-center justify-center transition-colors shrink-0 cursor-pointer shadow-lg"
                  aria-label="Subscribe"
                >
                  <Send size={18} />
                </button>
              </form>
            )}
          </div>
        </div>
      </div>
    </section>
  );
};
