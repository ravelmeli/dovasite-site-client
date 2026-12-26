import React from 'react';
import { motion } from 'motion/react';
import { ArrowUpRight } from 'lucide-react';

export const BlogSection: React.FC = () => {
  const blogs = [
    {
      featured: true,
      day: '02',
      month: 'NOV',
      category: 'Transport',
      title: 'Global Logistics Industry Adopts Greener Transportation Practices …',
      desc: 'Sustainable fleet electrification and bio-fuel maritime shipping are driving rapid decarbonization across cross-border freight routes.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/blg1-2.webp',
    },
    {
      featured: false,
      day: '02',
      month: 'NOV',
      category: 'Service Logistic',
      title: 'Advanced Tracking Enhances Reliability in Global Logistics …',
      desc: 'Next-generation IoT sensors and geofencing deliver continuous visibility for high-value transcontinental cargo.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/blg3-2.webp',
    },
    {
      featured: false,
      day: '02',
      month: 'NOV',
      category: 'Service Transportation',
      title: 'Multimodal Hubs Redefine Supply Chain Agility in 2026 …',
      desc: 'How integrated rail-sea interfaces optimize warehousing storage and cut dwell time by up to 40% globally.',
      image: 'https://themexriver.com/wp/logiver/wp-content/uploads/2025/11/blg1-2.webp',
    },
  ];

  return (
    <section id="blog" className="py-24 lg:py-36 bg-[#F8F9FA] relative">
      <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-8 mb-16">
          <div className="max-w-3xl">
            <div className="inline-flex items-center gap-2 mb-4">
              <span className="w-2.5 h-2.5 rounded-full bg-[#F94735]" />
              <span className="text-xs font-bold uppercase tracking-[0.2em] text-[#F94735]">
                Logiver Blog &amp; News
              </span>
            </div>
            <h2 className="text-3xl sm:text-4xl lg:text-5xl font-black uppercase text-[#0F313A] leading-tight">
              LATEST TRENDS IN LOGISTICS &amp; TRANSPORTATION.
            </h2>
          </div>

          <a
            href="#blog"
            className="group inline-flex items-center gap-4 bg-[#0F313A] text-white pl-7 pr-3 py-3 rounded-full font-bold text-sm uppercase tracking-wider hover:bg-[#FAC12E] hover:text-[#0F313A] transition-all duration-300 shadow-xl cursor-pointer self-start lg:self-auto shrink-0"
          >
            <span>View All Blogs</span>
            <span className="w-10 h-10 rounded-full bg-white group-hover:bg-[#0F313A] text-[#0F313A] group-hover:text-white flex items-center justify-center transition-all duration-300 transform group-hover:rotate-45">
              <ArrowUpRight size={18} />
            </span>
          </a>
        </div>

        {/* Blogs Layout */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Featured Large Card */}
          <div className="lg:col-span-6">
            <motion.div
              initial={{ opacity: 0, y: 25 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6 }}
              className="bg-white rounded-3xl overflow-hidden shadow-xl border border-gray-100 group h-full flex flex-col justify-between"
            >
              <div className="relative aspect-16/10 overflow-hidden">
                <img 
                  src={blogs[0].image} 
                  alt={blogs[0].title} 
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
                />
                {/* Date Badge */}
                <div className="absolute top-6 left-6 bg-[#FAC12E] text-[#0F313A] rounded-xl px-4 py-2.5 text-center shadow-lg font-black leading-none">
                  <span className="block text-2xl font-black">{blogs[0].day}</span>
                  <span className="block text-[10px] font-bold tracking-wider uppercase mt-0.5">{blogs[0].month}</span>
                </div>
              </div>

              <div className="p-8 sm:p-10 flex flex-col justify-between flex-1">
                <div>
                  <span className="inline-block text-xs font-bold uppercase tracking-wider text-[#F94735] mb-3">
                    {blogs[0].category}
                  </span>
                  <h3 className="text-2xl sm:text-3xl font-black uppercase text-[#0F313A] group-hover:text-[#F94735] transition-colors leading-snug mb-4">
                    <a href="#blog">{blogs[0].title}</a>
                  </h3>
                  <p className="text-gray-500 text-sm leading-relaxed mb-6">
                    {blogs[0].desc}
                  </p>
                </div>

                <div className="pt-6 border-t border-gray-100 flex items-center justify-between text-xs font-bold uppercase tracking-wider text-[#0F313A] group-hover:text-[#FAC12E] transition-colors">
                  <span>Read Full Article</span>
                  <ArrowUpRight size={16} />
                </div>
              </div>
            </motion.div>
          </div>

          {/* Secondary 2 Column Items */}
          <div className="lg:col-span-6 flex flex-col gap-8">
            {blogs.slice(1).map((blog, idx) => (
              <motion.div
                key={idx}
                initial={{ opacity: 0, y: 25 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.6, delay: idx * 0.2 }}
                className="bg-white rounded-3xl overflow-hidden shadow-xl border border-gray-100 group flex flex-col sm:flex-row items-stretch"
              >
                <div className="sm:w-5/12 relative aspect-16/10 sm:aspect-auto overflow-hidden shrink-0">
                  <img 
                    src={blog.image} 
                    alt={blog.title} 
                    className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
                  />
                  {/* Date Badge */}
                  <div className="absolute top-4 left-4 bg-[#FAC12E] text-[#0F313A] rounded-xl px-3.5 py-2 text-center shadow-md font-black leading-none">
                    <span className="block text-xl font-black">{blog.day}</span>
                    <span className="block text-[9px] font-bold tracking-wider uppercase mt-0.5">{blog.month}</span>
                  </div>
                </div>

                <div className="p-6 sm:p-8 flex flex-col justify-between flex-1">
                  <div>
                    <span className="inline-block text-xs font-bold uppercase tracking-wider text-[#F94735] mb-2">
                      {blog.category}
                    </span>
                    <h3 className="text-lg font-black uppercase text-[#0F313A] group-hover:text-[#F94735] transition-colors leading-snug mb-3">
                      <a href="#blog">{blog.title}</a>
                    </h3>
                    <p className="text-gray-500 text-xs leading-relaxed mb-4 line-clamp-2">
                      {blog.desc}
                    </p>
                  </div>

                  <div className="pt-4 border-t border-gray-100 flex items-center justify-between text-xs font-bold uppercase tracking-wider text-[#0F313A] group-hover:text-[#FAC12E] transition-colors">
                    <span>Read Full Story</span>
                    <ArrowUpRight size={15} />
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};
