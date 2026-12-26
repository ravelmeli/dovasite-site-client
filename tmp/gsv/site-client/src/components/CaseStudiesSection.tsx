import React, { useState } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { ArrowUpRight } from 'lucide-react';

export const CaseStudiesSection: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);

  const projects = [
    {
      id: '01',
      title: 'Global Supply Chain Optimization',
      desc: 'Streamlined operations for international manufacturers, reducing delivery times by 35% and cutting transit delays across North America and Europe.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/pro1.webp',
      tags: ['Logistic', 'Cargo', 'Transport'],
      metrics: '+35% Velocity'
    },
    {
      id: '02',
      title: 'Warehouse & Distribution Management',
      desc: 'Optimized storage and dispatch systems for faster order fulfillment for consumer tech brands with robotics-assisted inventory tracking.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/pro2.webp',
      tags: ['Logistic', 'Cargo', 'Transport'],
      metrics: '99.8% Accuracy'
    },
    {
      id: '03',
      title: 'Express E-Commerce Delivery',
      desc: 'Implemented rapid shipping solutions for online retailers, ensuring 99% next-day regional fulfillment rate with temperature-controlled guarantees.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/pro3.webp',
      tags: ['Logistic', 'Cargo', 'Transport'],
      metrics: '<24h Turnaround'
    },
    {
      id: '04',
      title: 'Bulk Cargo Transportation',
      desc: 'Managed large-scale shipments across continents with zero damage tolerance for heavy industrial machinery and infrastructure components.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/pro4.webp',
      tags: ['Logistic', 'Cargo', 'Transport'],
      metrics: 'Zero Incident'
    },
  ];

  return (
    <section id="project" className="py-24 lg:py-36 bg-[#F8F9FA] relative overflow-hidden">
      <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-8 mb-16">
          <div className="max-w-3xl">
            <div className="inline-flex items-center gap-2 mb-4">
              <span className="w-2.5 h-2.5 rounded-full bg-[#F94735]" />
              <span className="text-xs font-bold uppercase tracking-[0.2em] text-[#F94735]">
                Logiver Case Studies
              </span>
            </div>
            <h2 className="text-3xl sm:text-4xl lg:text-5xl font-black uppercase text-[#0F313A] leading-tight">
              OUR SUCCESSFUL GLOBAL TRANSPORTATION AND LOGISTICS PROJECTS SHOWCASE.
            </h2>
          </div>

          <a
            href="#project"
            className="group inline-flex items-center gap-4 bg-[#0F313A] text-white pl-7 pr-3 py-3 rounded-full font-bold text-sm uppercase tracking-wider hover:bg-[#FAC12E] hover:text-[#0F313A] transition-all duration-300 shadow-xl cursor-pointer self-start lg:self-auto shrink-0"
          >
            <span>View All Projects</span>
            <span className="w-10 h-10 rounded-full bg-white group-hover:bg-[#0F313A] text-[#0F313A] group-hover:text-white flex items-center justify-center transition-all duration-300 transform group-hover:rotate-45">
              <ArrowUpRight size={18} />
            </span>
          </a>
        </div>

        {/* Interactive Case Studies Tabs / Showcase */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          {/* Numbers Selector Column (Left) */}
          <div className="lg:col-span-2 flex lg:flex-col gap-3 justify-center lg:justify-start">
            {projects.map((proj, idx) => (
              <button
                key={idx}
                onClick={() => setActiveTab(idx)}
                className={`py-4 px-6 rounded-xl font-black text-xl tracking-wider transition-all duration-300 flex items-center justify-center lg:justify-between cursor-pointer ${
                  activeTab === idx
                    ? 'bg-[#0F313A] text-[#FAC12E] shadow-xl scale-105'
                    : 'bg-white text-gray-400 hover:text-[#0F313A] hover:bg-white/80 border border-gray-100'
                }`}
              >
                <span>{proj.id}</span>
                <span className="hidden lg:inline text-xs font-bold opacity-60">
                  {idx === activeTab ? 'VIEWING' : 'OPEN'}
                </span>
              </button>
            ))}
          </div>

          {/* Active Case Study Spotlight Card (Right) */}
          <div className="lg:col-span-10">
            <AnimatePresence mode="wait">
              {projects.map((proj, idx) => {
                if (idx !== activeTab) return null;
                return (
                  <motion.div
                    key={proj.id}
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: -20 }}
                    transition={{ duration: 0.4 }}
                    className="bg-white rounded-3xl p-6 sm:p-10 shadow-2xl border border-gray-100 overflow-hidden"
                  >
                    {/* Big Image Container */}
                    <div className="relative aspect-16/9 w-full rounded-2xl overflow-hidden mb-8 shadow-md group">
                      <img 
                        src={proj.image} 
                        alt={proj.title} 
                        className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
                      />
                      <div className="absolute top-5 right-5 bg-[#0F313A]/90 backdrop-blur-md text-[#FAC12E] font-extrabold text-xs uppercase px-4 py-2 rounded-full tracking-wider border border-[#FAC12E]/30">
                        {proj.metrics}
                      </div>
                    </div>

                    {/* Bottom Details and Tags */}
                    <div className="flex flex-col md:flex-row md:items-center justify-between gap-6">
                      <div className="max-w-2xl">
                        <h3 className="text-2xl sm:text-3xl font-black uppercase text-[#0F313A] mb-3 leading-snug">
                          {proj.title}
                        </h3>
                        <p className="text-gray-600 text-sm sm:text-base leading-relaxed">
                          {proj.desc}
                        </p>
                      </div>

                      {/* Tags */}
                      <div className="flex flex-wrap items-center gap-2 shrink-0">
                        {proj.tags.map((tag, tIdx) => (
                          <span 
                            key={tIdx} 
                            className="bg-[#F8F9FA] text-[#0F313A] text-xs font-bold uppercase tracking-wider px-4 py-2 rounded-lg border border-gray-200"
                          >
                            {tag}
                          </span>
                        ))}
                      </div>
                    </div>
                  </motion.div>
                );
              })}
            </AnimatePresence>
          </div>
        </div>
      </div>
    </section>
  );
};
