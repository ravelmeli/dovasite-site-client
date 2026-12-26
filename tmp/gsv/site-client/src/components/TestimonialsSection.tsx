import React, { useState } from 'react';
import { Star, ChevronLeft, ChevronRight, CheckCircle2 } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const TestimonialsSection: React.FC = () => {
  const { t, lang } = useLanguage();

  const testimonials = [
    {
      name: 'Dr. Alain Tchakounte',
      role: lang === 'FR' ? 'Médecin biologiste · Yaoundé (Bastos)' : 'Clinical Biologist · Yaounde (Bastos)',
      location: lang === 'FR' ? 'Colis Aérien Express (Équipement & Ordinateur)' : 'Express Air Cargo (Laptop & Equipment)',
      content: lang === 'FR'
        ? 'J’avais besoin d’un MacBook Pro configuré aux USA pour mon laboratoire à Yaoundé. En passant par l’adresse de GSV à Washington DC, le colis a été réceptionné le lundi chez eux et je l’ai retiré en main propre à Yaoundé le samedi suivant. Dédouanement impeccable, aucun accroc !'
        : 'I needed a customized MacBook Pro from the USA for my laboratory in Yaounde. Using GSV\'s Washington DC address, my parcel arrived at their hub on Monday and I collected it in Yaounde the following Saturday. Flawless customs clearance with zero friction!',
    },
    {
      name: 'Mireille Ngono',
      role: lang === 'FR' ? 'Boutique cosmétiques · Douala (Akwa)' : 'Cosmetics Retailer · Douala (Akwa)',
      location: lang === 'FR' ? 'Fret Aérien & Consolidation de colis' : 'Air Cargo & Package Consolidation',
      content: lang === 'FR'
        ? 'J’expédie régulièrement mes commandes de lotions, parfums et soins achetés chez Target et Sephora. Grâce au regroupement gratuit à Washington DC, GSV me fait économiser plus de 30% sur mes envois aériens et tout arrive scellé sans aucune casse en moins d’une semaine.'
        : 'I regularly ship my orders of skincare, perfumes, and cosmetics bought from Target and Sephora. With free consolidation in Washington DC, GSV saves me over 30% on air freight, and everything arrives tightly sealed with zero breakage in under a week.',
    },
    {
      name: 'Samuel Ebanda',
      role: lang === 'FR' ? 'Diaspora camerounaise · Silver Spring, Maryland (USA)' : 'Cameroonian Diaspora · Silver Spring, MD (USA)',
      location: lang === 'FR' ? 'Envoi régulier à la famille à Douala' : 'Family shipments to Douala',
      content: lang === 'FR'
        ? 'Habitant tout près de Washington DC, je dépose directement mes paquets à leur adresse sur Holmead Place. L’équipe est super accueillante et professionnelle. Mes parents à Douala sont informés par SMS dès que le colis est prêt. C’est la sérénité totale.'
        : 'Living right next to Washington DC, I drop off my packages directly at their Holmead Place warehouse. The staff is welcoming and professional. My parents in Douala receive instant SMS updates as soon as parcels are ready. Total peace of mind.',
    },
    {
      name: 'Carine Mbida',
      role: lang === 'FR' ? 'Créatrice de mode · Douala (Bonapriso)' : 'Fashion Designer · Douala (Bonapriso)',
      location: lang === 'FR' ? 'Service Achats Assistés (Amazon & Shein US)' : 'Assisted Purchases (Amazon & Shein US)',
      content: lang === 'FR'
        ? 'N’ayant pas de carte de crédit internationale, le service d’achat assisté de GSV a été magique. J’ai juste envoyé mes liens d’articles par WhatsApp, j’ai payé en FCFA par virement local, et ils se sont occupés de tout jusqu’à la livraison à mon atelier.'
        : 'Without an international credit card, GSV\'s assisted purchase service has been a game-changer. I simply sent item links via WhatsApp, paid in FCFA locally, and they took care of everything right to my fashion studio.',
    },
  ];

  const [currentIndex, setCurrentIndex] = useState(0);

  const prev = () => {
    setCurrentIndex((prev) => (prev === 0 ? testimonials.length - 1 : prev - 1));
  };

  const next = () => {
    setCurrentIndex((prev) => (prev === testimonials.length - 1 ? 0 : prev + 1));
  };

  return (
    <section className="py-24 bg-white border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-14 gap-6">
          <div>
            <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
              <Star size={14} className="text-[#FAB71A] fill-[#FAB71A]" />
              <span>{t('test.badge')}</span>
            </div>
            <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight">
              {t('test.title')}
            </h2>
          </div>

          {/* Navigation Controls */}
          <div className="flex items-center gap-2">
            <button
              onClick={prev}
              className="w-11 h-11 rounded-xl border border-slate-200 flex items-center justify-center text-slate-700 hover:bg-[#0B2A63] hover:text-white transition-colors cursor-pointer"
              aria-label="Previous review"
            >
              <ChevronLeft size={20} />
            </button>
            <button
              onClick={next}
              className="w-11 h-11 rounded-xl border border-slate-200 flex items-center justify-center text-slate-700 hover:bg-[#0B2A63] hover:text-white transition-colors cursor-pointer"
              aria-label="Next review"
            >
              <ChevronRight size={20} />
            </button>
          </div>
        </div>

        {/* 2-Column Desktop Grid with Active Focus */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {[
            testimonials[currentIndex],
            testimonials[(currentIndex + 1) % testimonials.length],
          ].map((tItem, idx) => (
            <div
              key={idx}
              className="bg-slate-50 rounded-2xl p-7 sm:p-8 border border-slate-200/90 flex flex-col justify-between shadow-2xs relative"
            >
              <div>
                {/* Stars and Type */}
                <div className="flex items-center justify-between mb-5">
                  <div className="flex items-center gap-1 text-[#FAB71A]">
                    {[...Array(5)].map((_, i) => (
                      <Star key={i} size={16} className="fill-[#FAB71A]" />
                    ))}
                  </div>
                  <span className="text-[11px] font-semibold text-slate-500 bg-white px-2.5 py-1 rounded-md border border-slate-200">
                    {tItem.location}
                  </span>
                </div>

                <p className="text-sm sm:text-base text-slate-700 leading-relaxed mb-6 italic">
                  "{tItem.content}"
                </p>
              </div>

              <div className="flex items-center justify-between pt-5 border-t border-slate-200/80">
                <div>
                  <h4 className="text-sm font-bold text-[#0B2A63]">{tItem.name}</h4>
                  <p className="text-xs text-slate-500">{tItem.role}</p>
                </div>
                <span className="text-[11px] font-mono text-emerald-700 flex items-center gap-1">
                  <CheckCircle2 size={13} />
                  <span>{t('test.verified')}</span>
                </span>
              </div>
            </div>
          ))}
        </div>

      </div>
    </section>
  );
};
