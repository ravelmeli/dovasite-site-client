import React from 'react';
import { useLanguage } from '../context/LanguageContext';

export const BrandsSection: React.FC = () => {
  const { t, lang } = useLanguage();

  const stores = [
    { name: 'Amazon US', desc: lang === 'FR' ? 'Livraison 24/48h à notre hub' : '24/48h delivery to hub' },
    { name: 'Apple Store USA', desc: 'iPhones, MacBooks, iPads' },
    { name: 'eBay', desc: lang === 'FR' ? 'Électronique & pièces d\'occasion' : 'Electronics & certified parts' },
    { name: 'Walmart', desc: lang === 'FR' ? 'Produits du quotidien & multimédia' : 'Everyday goods & electronics' },
    { name: 'Best Buy', desc: lang === 'FR' ? 'High-tech & ordinateurs' : 'Computers & high-tech' },
    { name: 'Target', desc: lang === 'FR' ? 'Mode, puériculture & maison' : 'Fashion, baby & home' },
    { name: 'Shein USA', desc: lang === 'FR' ? 'Mode et vêtements tendance' : 'Trending fashion & apparel' },
    { name: 'Sephora US', desc: lang === 'FR' ? 'Cosmétiques & soins authentiques' : 'Authentic skincare & cosmetics' },
  ];

  return (
    <section className="py-14 bg-white border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-8">
          <span className="text-xs font-bold uppercase tracking-widest text-slate-400">
            {t('brands.title')}
          </span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-4">
          {stores.map((store, idx) => (
            <div
              key={idx}
              className="p-4 rounded-xl bg-slate-50 border border-slate-200/80 text-center hover:bg-slate-100 transition-colors flex flex-col justify-center"
            >
              <span className="text-sm font-bold text-[#0B2A63] block truncate">
                {store.name}
              </span>
              <span className="text-[10px] text-slate-500 mt-0.5 line-clamp-1">
                {store.desc}
              </span>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};
