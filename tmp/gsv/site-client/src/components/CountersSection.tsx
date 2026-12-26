import React from 'react';
import { Plane, Package, Clock, ShieldCheck } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const CountersSection: React.FC = () => {
  const { t } = useLanguage();

  const stats = [
    {
      icon: Clock,
      value: t('count.c1_val'),
      unit: t('count.c1_unit'),
      label: t('count.c1_label'),
      description: t('count.c1_sub'),
    },
    {
      icon: Package,
      value: t('count.c2_val'),
      unit: t('count.c2_unit'),
      label: t('count.c2_label'),
      description: t('count.c2_sub'),
    },
    {
      icon: ShieldCheck,
      value: t('count.c3_val'),
      unit: t('count.c3_unit'),
      label: t('count.c3_label'),
      description: t('count.c3_sub'),
    },
    {
      icon: Plane,
      value: t('count.c4_val'),
      unit: t('count.c4_unit'),
      label: t('count.c4_label'),
      description: t('count.c4_sub'),
    },
  ];

  return (
    <section className="bg-[#0B2A63] text-white py-16 border-y border-white/10">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-8 divide-y lg:divide-y-0 lg:divide-x divide-white/10">
          {stats.map((stat, idx) => {
            const Icon = stat.icon;
            return (
              <div key={idx} className={`pt-6 lg:pt-0 ${idx > 0 ? 'lg:pl-8' : ''}`}>
                <div className="w-12 h-12 rounded-xl bg-white/10 text-[#FAB71A] flex items-center justify-center mb-4">
                  <Icon size={24} />
                </div>
                <div className="flex flex-wrap items-baseline gap-1.5 font-mono">
                  <span className="text-3xl sm:text-4xl font-black text-white tabular-nums tracking-tight">
                    {stat.value}
                  </span>
                  <span className="text-xs font-bold text-[#FAB71A] uppercase tracking-wider">
                    {stat.unit}
                  </span>
                </div>
                <h4 className="text-sm font-bold text-white mt-1">
                  {stat.label}
                </h4>
                <p 
                  className="text-xs text-white/60 mt-0.5"
                  dangerouslySetInnerHTML={{ __html: stat.description }}
                />
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
};
