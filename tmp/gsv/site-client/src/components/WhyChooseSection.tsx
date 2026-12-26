import React from 'react';
import { ShieldCheck, Zap, Eye, Headphones } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { warehouseHandling } from '../assets/images';

interface WhyChooseSectionProps {
  onDiscoverClick: () => void;
}

export const WhyChooseSection: React.FC<WhyChooseSectionProps> = ({ onDiscoverClick }) => {
  const { t, lang } = useLanguage();

  const pillars = [
    {
      icon: ShieldCheck,
      title: lang === 'FR' ? 'Livraison Sécurisée' : 'Secure Delivery',
      subtitle: lang === 'FR' ? 'Vos colis entre de bonnes mains' : 'Your parcels in trusted hands',
      description: lang === 'FR'
        ? 'Chaque paquet reçu au 3479 Holmead Pl NW est inspecté, pesé et étiqueté avec un code-barres unique. Nos scellés de sécurité garantissent qu\'aucun colis n\'est ouvert illégalement.'
        : 'Every parcel received at 3479 Holmead Pl NW is inspected, weighed, and barcoded. Tamper-proof seals guarantee no unauthorized opening.',
    },
    {
      icon: Zap,
      title: lang === 'FR' ? 'Rapidité Garantie' : 'Guaranteed Speed',
      subtitle: lang === 'FR' ? 'Traitement rapide et efficace' : 'Fast and efficient handling',
      description: lang === 'FR'
        ? 'Pas d\'attente de plusieurs semaines pour remplir un vol. Nos expéditions aériennes décollent chaque semaine pour une arrivée à Douala ou Yaoundé en 5 à 7 jours ouvrés.'
        : 'No waiting for weeks to fill an aircraft. Scheduled cargo flights depart every week for delivery in Douala or Yaounde in 5 to 7 business days.',
    },
    {
      icon: Eye,
      title: lang === 'FR' ? 'Suivi sur WhatsApp' : 'Tracking on WhatsApp',
      subtitle: lang === 'FR' ? 'Suivez votre colis à chaque étape' : 'Track your parcel at every milestone',
      description: lang === 'FR'
        ? 'Dès la réception aux USA, vous recevez une confirmation avec photos si souhaité. Vous savez exactement quand votre colis décolle, atterrit et est prêt pour retrait.'
        : 'From receiving in the USA, you receive confirmation with photos upon request. Know precisely when your parcel departs, lands, and is ready for collection.',
    },
    {
      icon: Headphones,
      title: lang === 'FR' ? 'Service Client Disponible' : 'Dedicated Support',
      subtitle: lang === 'FR' ? 'Nous sommes là pour vous accompagner' : 'Here to assist you 7 days a week',
      description: lang === 'FR'
        ? 'Une équipe réactive joignable directement par WhatsApp au +1 (202) 528-5958 pour répondre à vos questions et vous aider avec vos commandes en ligne sur les sites US.'
        : 'A responsive team available on WhatsApp at +1 (202) 528-5958 to answer questions and assist with US online shopping.',
    },
  ];

  return (
    <section className="py-24 bg-gradient-to-b from-white to-slate-50 border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          {/* Left Column: Pillars list */}
          <div className="lg:col-span-7">
            <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
              <span className="text-[#FAB71A] font-black">★</span>
              <span>{t('why.badge')}</span>
            </div>

            <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight leading-tight mb-4">
              {t('why.title')}
            </h2>

            <p className="text-base text-slate-600 mb-8 leading-relaxed">
              {t('why.desc')}
            </p>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-5 mb-8">
              {pillars.map((pillar, idx) => {
                const Icon = pillar.icon;
                return (
                  <div
                    key={idx}
                    className="p-5 rounded-2xl bg-white border border-slate-200/90 shadow-2xs hover:border-[#0B2A63]/40 transition-colors"
                  >
                    <div className="w-11 h-11 rounded-xl bg-[#0B2A63] text-[#FAB71A] flex items-center justify-center mb-3">
                      <Icon size={22} />
                    </div>
                    <h3 className="text-base font-bold text-[#0B2A63] mb-1">
                      {pillar.title}
                    </h3>
                    <div className="text-xs font-semibold text-emerald-700 mb-2">
                      {pillar.subtitle}
                    </div>
                    <p className="text-xs text-slate-600 leading-relaxed">
                      {pillar.description}
                    </p>
                  </div>
                );
              })}
            </div>

            <div className="p-4 rounded-xl bg-[#0B2A63] text-white flex flex-col sm:flex-row items-center justify-between gap-4">
              <div>
                <span className="text-xs text-[#FAB71A] font-bold block uppercase tracking-wider">
                  {t('why.mission_title')}
                </span>
                <span 
                  className="text-sm font-semibold text-white"
                  dangerouslySetInnerHTML={{ __html: t('why.mission_text') }}
                />
              </div>
              <a
                href="#guide-adresse"
                className="px-5 py-2.5 rounded-lg bg-[#FAB71A] text-[#0B2A63] font-bold text-xs uppercase tracking-wider hover:bg-[#f5aa0c] transition-colors shrink-0"
              >
                {t('why.btn_start')}
              </a>
            </div>
          </div>

          {/* Right Column: Visual Warehouse Photography */}
          <div className="lg:col-span-5 relative">
            <div className="relative rounded-2xl overflow-hidden shadow-2xl border border-slate-200">
              <img
                src={warehouseHandling}
                alt="Inspection and scanning at GSV Logistics Washington DC hub"
                className="w-full h-auto object-cover"
                referrerPolicy="no-referrer"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-[#061838]/70 via-transparent to-transparent" />
              
              <div className="absolute bottom-5 left-5 right-5 text-white">
                <span className="text-xs font-mono uppercase tracking-wider text-[#FAB71A] font-bold block mb-1">
                  {t('why.hub_tag')}
                </span>
                <p className="text-xs text-white/90">
                  {t('why.hub_sub')}
                </p>
              </div>
            </div>
          </div>

        </div>

      </div>
    </section>
  );
};
