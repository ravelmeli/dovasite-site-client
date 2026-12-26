import React from 'react';
import { Plane, Layers, ShoppingCart, ArrowRight, Check } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const FeatureCards: React.FC = () => {
  const { t } = useLanguage();

  const cards = [
    {
      id: 'air',
      icon: Plane,
      title: t('feat.air.title'),
      subtitle: t('feat.air.timing'),
      description: t('feat.air.desc'),
      features: [t('feat.air.f1'), t('feat.air.f2'), t('feat.air.f3')],
      badgeColor: 'bg-blue-100 text-[#0B2A63]',
      linkText: t('feat.air.link'),
      href: '#calculateur',
    },
    {
      id: 'consol',
      icon: Layers,
      title: t('feat.consol.title'),
      subtitle: t('feat.consol.timing'),
      description: t('feat.consol.desc'),
      features: [t('feat.consol.f1'), t('feat.consol.f2'), t('feat.consol.f3')],
      badgeColor: 'bg-amber-100 text-amber-900',
      linkText: t('feat.consol.link'),
      href: '#guide-adresse',
    },
    {
      id: 'assisted',
      icon: ShoppingCart,
      title: t('feat.shop.title'),
      subtitle: t('feat.shop.timing'),
      description: t('feat.shop.desc'),
      features: [t('feat.shop.f1'), t('feat.shop.f2'), t('feat.shop.f3')],
      badgeColor: 'bg-emerald-100 text-emerald-900',
      linkText: t('feat.shop.link'),
      href: '#contact',
    },
  ];

  return (
    <section className="relative -mt-10 lg:-mt-14 z-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {cards.map((card) => {
          const Icon = card.icon;
          return (
            <div
              key={card.id}
              className="bg-white rounded-2xl p-7 shadow-lg border border-slate-200/90 flex flex-col justify-between hover:shadow-xl transition-all duration-300 group"
            >
              <div>
                <div className="flex items-center justify-between mb-5">
                  <div className="w-14 h-14 rounded-xl bg-[#0B2A63] text-[#FAB71A] flex items-center justify-center group-hover:scale-105 transition-transform shadow-sm">
                    <Icon size={28} />
                  </div>
                  <span className={`text-xs font-bold px-3 py-1 rounded-full ${card.badgeColor}`}>
                    {card.subtitle}
                  </span>
                </div>

                <h3 className="text-xl font-bold text-[#0B2A63] mb-2 group-hover:text-[#15459E] transition-colors">
                  {card.title}
                </h3>
                
                <p className="text-sm text-slate-600 mb-5 leading-relaxed">
                  {card.description}
                </p>

                <div className="space-y-2 border-t border-slate-100 pt-4 mb-6">
                  {card.features.map((feat, fIdx) => (
                    <div key={fIdx} className="flex items-center gap-2 text-xs font-medium text-slate-700">
                      <Check size={14} className="text-emerald-600 shrink-0" />
                      <span>{feat}</span>
                    </div>
                  ))}
                </div>
              </div>

              <a
                href={card.href}
                className="inline-flex items-center justify-between w-full pt-4 border-t border-slate-100 text-xs font-bold uppercase tracking-wider text-[#0B2A63] group-hover:text-[#FAB71A] transition-colors"
              >
                <span>{card.linkText}</span>
                <ArrowRight size={16} className="group-hover:translate-x-1 transition-transform" />
              </a>
            </div>
          );
        })}
      </div>
    </section>
  );
};
