import React from 'react';
import { Check, ShieldCheck, ArrowRight } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

interface PricingSectionProps {
  onSelectPlan: (planName: string, price: string) => void;
}

export const PricingSection: React.FC<PricingSectionProps> = ({ onSelectPlan }) => {
  const { t, lang } = useLanguage();

  const plans = [
    {
      name: lang === 'FR' ? 'Fret Aérien Standard' : 'Standard Air Cargo',
      price: '15 $',
      unit: '/ kg',
      xaf: '≈ 9 300 FCFA / kg',
      transitTime: lang === 'FR' ? '5 à 7 jours ouvrés' : '5 to 7 business days',
      description: lang === 'FR' 
        ? 'Pour vêtements, cosmétiques, chaussures, accessoires et colis du quotidien.'
        : 'For apparel, shoes, cosmetics, supplements, and everyday parcels.',
      featured: false,
      features: lang === 'FR' ? [
        'Départ régulier chaque semaine',
        'Réception au hub Washington DC',
        'Pesée officielle au gramme près',
        'Dédouanement standard inclus',
        'Retrait à Douala ou Yaoundé',
      ] : [
        'Weekly scheduled departures',
        'Check-in at Washington DC hub',
        'Certified electronic weighing',
        'Standard customs clearance included',
        'Pickup in Douala or Yaounde',
      ],
      cta: lang === 'FR' ? 'Choisir ce tarif' : 'Select this rate',
    },
    {
      name: lang === 'FR' ? 'Fret Aérien High-Tech' : 'High-Tech Air Cargo',
      price: '18 $',
      unit: '/ kg',
      xaf: '≈ 11 160 FCFA / kg',
      transitTime: lang === 'FR' ? '5 à 7 jours ouvrés' : '5 to 7 business days',
      description: lang === 'FR'
        ? 'Pour appareils électroniques de valeur : smartphones, ordinateurs portables, tablettes.'
        : 'For high-value electronics: smartphones, laptops, cameras, and tablets.',
      featured: true,
      badge: lang === 'FR' ? 'Le Plus Demandé' : 'Most Popular',
      features: lang === 'FR' ? [
        'Priorité haute & emballage sous bulle',
        'Assurance colis et valeur déclarée',
        'Traçabilité rigoureuse par IMEI / SN',
        'Dédouanement informatique inclus',
        'Remise en mains propres sécurisée',
      ] : [
        'High priority & protective bubble packing',
        'Declared value coverage & insurance',
        'Strict serial / IMEI unit tracking',
        'Computer & telecom customs clearance',
        'Secure verified hand delivery',
      ],
      cta: lang === 'FR' ? 'Expédier mon matériel' : 'Ship my electronics',
    },
    {
      name: lang === 'FR' ? 'Achats Assistés USA' : 'Assisted Purchases USA',
      price: '7%',
      unit: lang === 'FR' ? 'de commission' : 'service fee',
      xaf: lang === 'FR' ? 'Règlement en FCFA local' : 'Local payment in FCFA',
      transitTime: lang === 'FR' ? 'Commande passée en 24h' : 'Order placed in 24h',
      description: lang === 'FR'
        ? 'Nous payons vos articles sur Amazon, eBay, Walmart ou Apple Store USA avec nos cartes bancaires.'
        : 'We purchase your items on Amazon, eBay, Walmart, or Apple Store USA with verified US cards.',
      featured: false,
      features: lang === 'FR' ? [
        'Pas besoin de carte bancaire américaine',
        'Paiement en espèces ou virement au Cameroun',
        'Vérification des colis reçus en entrepôt',
        'Regroupement gratuit d\'achats multiples',
        'Accès aux ventes privées & soldes US',
      ] : [
        'No US bank card or account required',
        'Local payment via bank transfer or deposit',
        'Warehouse inspection upon arrival',
        'Free multi-store consolidation',
        'Access to US promotional sales & discounts',
      ],
      cta: lang === 'FR' ? 'Lancer un achat assisté' : 'Start assisted purchase',
    },
  ];

  return (
    <section id="tarifs" className="py-24 bg-white border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Header */}
        <div className="max-w-3xl mx-auto text-center mb-16">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
            <ShieldCheck size={14} className="text-[#FAB71A]" />
            <span>{t('price.badge')}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight">
            {t('price.title')}
          </h2>
          <p className="mt-4 text-base sm:text-lg text-slate-600">
            {t('price.desc')}
          </p>
        </div>

        {/* Pricing Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 items-stretch max-w-6xl mx-auto">
          {plans.map((plan, idx) => (
            <div
              key={idx}
              className={`rounded-2xl p-7 flex flex-col justify-between transition-all duration-300 ${
                plan.featured
                  ? 'bg-[#0B2A63] text-white shadow-xl ring-2 ring-[#FAB71A] -translate-y-2'
                  : 'bg-slate-50 text-slate-800 border border-slate-200 hover:shadow-lg'
              }`}
            >
              <div>
                {/* Optional Badge */}
                <div className="flex items-center justify-between h-7 mb-4">
                  {plan.badge ? (
                    <span className="px-3 py-1 rounded-full bg-[#FAB71A] text-[#0B2A63] font-black text-xs uppercase tracking-wider">
                      {plan.badge}
                    </span>
                  ) : <span />}
                  <span className={`text-xs font-medium ${plan.featured ? 'text-white/70' : 'text-slate-500'}`}>
                    {plan.transitTime}
                  </span>
                </div>

                <h3 className={`text-lg font-bold mb-2 ${plan.featured ? 'text-white' : 'text-[#0B2A63]'}`}>
                  {plan.name}
                </h3>
                <p className={`text-xs mb-5 ${plan.featured ? 'text-slate-300' : 'text-slate-500'}`}>
                  {plan.description}
                </p>

                {/* Price block */}
                <div className="mb-6 pb-6 border-b border-slate-200/50">
                  <div className="flex items-baseline gap-1 font-mono">
                    <span className={`text-3xl sm:text-4xl font-black tabular-nums ${plan.featured ? 'text-[#FAB71A]' : 'text-[#0B2A63]'}`}>
                      {plan.price}
                    </span>
                    <span className={`text-xs font-semibold ${plan.featured ? 'text-white/80' : 'text-slate-500'}`}>
                      {plan.unit}
                    </span>
                  </div>
                  <div className={`text-xs font-medium mt-1 ${plan.featured ? 'text-white/70' : 'text-slate-500'}`}>
                    {plan.xaf}
                  </div>
                </div>

                {/* Features list */}
                <div className="space-y-2.5 mb-8">
                  {plan.features.map((feat, fIdx) => (
                    <div key={fIdx} className="flex items-start gap-2.5 text-xs">
                      <Check
                        size={15}
                        className={`shrink-0 mt-0.5 ${plan.featured ? 'text-[#FAB71A]' : 'text-emerald-600'}`}
                      />
                      <span className={plan.featured ? 'text-slate-200' : 'text-slate-700'}>
                        {feat}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Action CTA */}
              <button
                type="button"
                onClick={() => onSelectPlan(plan.name, plan.price)}
                className={`w-full py-3.5 px-4 rounded-xl font-bold text-xs uppercase tracking-wider transition-all flex items-center justify-center gap-2 cursor-pointer shadow-sm ${
                  plan.featured
                    ? 'bg-[#FAB71A] hover:bg-[#f5aa0c] text-[#0B2A63]'
                    : 'bg-[#0B2A63] hover:bg-[#15459E] text-white'
                }`}
              >
                <span>{plan.cta}</span>
                <ArrowRight size={14} />
              </button>
            </div>
          ))}
        </div>

        {/* Note on customs and items */}
        <div className="mt-12 p-4 rounded-xl bg-slate-100 border border-slate-200 text-center text-xs text-slate-600 max-w-2xl mx-auto">
          {t('price.b2b_note')}{' '}
          <a href="#contact" className="text-[#0B2A63] font-bold underline hover:text-[#FAB71A]">
            {t('price.b2b_link')}
          </a>
        </div>

      </div>
    </section>
  );
};
