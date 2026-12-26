import React, { useState } from 'react';
import { MessageSquare, MapPin, Package, Plane, FileCheck, Home } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

const STEPS = [
  { icon: MapPin, fr: ['Reçu à Washington DC', 'Votre colis est pesé et étiqueté à votre nom.'], en: ['Received in Washington DC', 'Your parcel is weighed and labeled with your name.'] },
  { icon: Package, fr: ['Préparé pour le départ', 'Nous regroupons vos achats dans un seul carton.'], en: ['Ready for departure', 'We combine your purchases into one carton.'] },
  { icon: Plane, fr: ['En vol vers le Cameroun', 'Départ chaque semaine, 5 à 7 jours ouvrés.'], en: ['In flight to Cameroon', 'Weekly departure, 5 to 7 business days.'] },
  { icon: FileCheck, fr: ['À la douane', 'Notre équipe s’occupe des formalités.'], en: ['At customs', 'Our team handles the paperwork.'] },
  { icon: Home, fr: ['Prêt pour vous', 'Retrait en agence ou livraison à domicile.'], en: ['Ready for you', 'Branch pickup or home delivery.'] },
];

export const TrackingSection: React.FC = () => {
  const { t, lang } = useLanguage();
  const [searchInput, setSearchInput] = useState('');
  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    const ref = searchInput.trim();
    const msg = lang === 'FR' ? `Bonjour GSV, où est mon colis ? Référence : ${ref}` : `Hello GSV, where is my parcel? Reference: ${ref}`;
    window.open(`https://wa.me/12025285958?text=${encodeURIComponent(msg)}`, '_blank', 'noopener');
  };

  return (
    <section id="suivi" className="py-20 bg-white border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-12">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
            <Plane size={14} className="text-[#FAB71A]" />
            <span>{t('track.badge')}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight">
            {t('track.title')}
          </h2>
          <p className="mt-3 text-base sm:text-lg text-slate-600">
            {t('track.desc')}
          </p>
        </div>

        {/* Tracking Search Input */}
        <div className="max-w-2xl mx-auto mb-10">
          <form onSubmit={handleSearch} className="relative flex items-center">
            <input
              type="text"
              required
              aria-label={t('track.placeholder')}
              value={searchInput}
              onChange={(e) => setSearchInput(e.target.value)}
              placeholder={t('track.placeholder')}
              className="w-full pl-5 pr-32 py-4 rounded-xl border-2 border-slate-200 text-sm sm:text-base font-medium text-slate-800 placeholder-slate-400 focus:outline-none focus:border-[#0B2A63] shadow-sm transition-all"
            />
            <button
              type="submit"
              className="absolute right-2 top-2 bottom-2 px-5 rounded-lg bg-[#0B2A63] hover:bg-[#15459E] text-white font-bold text-xs sm:text-sm uppercase tracking-wider flex items-center gap-2 transition-colors cursor-pointer"
            >
              <MessageSquare size={16} />
              <span>{t('track.btn_search')}</span>
            </button>
          </form>

        </div>

        <ol className="grid gap-6 lg:grid-cols-5 lg:gap-4 relative">
          <span aria-hidden="true" className="absolute left-6 top-6 bottom-6 w-0.5 bg-slate-200 lg:left-[10%] lg:right-[10%] lg:bottom-auto lg:w-auto lg:h-0.5" />
          {STEPS.map((step, i) => {
            const [title, text] = lang === 'FR' ? step.fr : step.en;
            return (
              <li key={i} className="relative flex gap-4 lg:flex-col lg:items-center lg:text-center">
                <span className={`w-12 h-12 shrink-0 rounded-full flex items-center justify-center ring-8 ring-white ${i === 2 ? 'bg-[#FAB71A] text-[#0B2A63]' : 'bg-[#0B2A63] text-white'}`}>
                  <step.icon size={20} />
                </span>
                <div>
                  <h3 className="text-base font-bold text-[#0B2A63]">{title}</h3>
                  <p className="text-sm text-slate-600 mt-1">{text}</p>
                </div>
              </li>
            );
          })}
        </ol>

      </div>
    </section>
  );
};
