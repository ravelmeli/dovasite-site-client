import React from 'react';
import { ArrowRight, ShieldCheck, Clock, MapPin, ShoppingBag } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { heroAirCargo } from '../assets/images';

interface HeroProps {
  onDiscoverClick: () => void;
  onOpenNotifyModal: () => void;
}

export const Hero: React.FC<HeroProps> = ({ onDiscoverClick, onOpenNotifyModal }) => {
  const { t } = useLanguage();

  return (
    <section id="hero" className="relative min-h-[640px] lg:min-h-[720px] flex items-center bg-[#061838] overflow-hidden">
      {/* Background Hero Image with Measured Scrim */}
      <div className="absolute inset-0 z-0">
        <img
          src={heroAirCargo}
          alt="GSV Air Freight Cargo Transport USA Cameroon"
          className="w-full h-full object-cover object-center opacity-30 transform scale-105 transition-transform duration-1000"
          referrerPolicy="no-referrer"
        />
        <div className="absolute inset-0 bg-gradient-to-r from-[#061838] via-[#061838]/85 to-transparent" />
        <div className="absolute inset-0 bg-gradient-to-t from-[#061838] via-transparent to-transparent" />
      </div>

      {/* Floating Airline Route Graphic */}
      <div className="absolute right-6 lg:right-24 top-1/2 -translate-y-1/2 hidden xl:block z-10 pointer-events-none opacity-20">
        <svg width="400" height="400" viewBox="0 0 200 200" fill="none" stroke="#FAB71A" strokeWidth="1">
          <circle cx="100" cy="100" r="80" strokeDasharray="4 4" />
          <path d="M40 120 Q100 40 160 120" stroke="#FAB71A" strokeWidth="2" fill="none" />
        </svg>
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 lg:py-28">
        <div className="max-w-3xl">
          
          {/* Slogan Kicker */}
          <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-white/10 backdrop-blur-md border border-white/15 text-[#FAB71A] text-xs font-bold tracking-wider uppercase mb-5">
            <span className="w-2 h-2 rounded-full bg-[#FAB71A]" />
            <span>{t('hero.badge')}</span>
          </div>

          {/* Main Headline */}
          <h1 className="text-3xl sm:text-5xl lg:text-6xl font-black text-white tracking-tight leading-[1.12] mb-6" style={{ textWrap: 'balance' }}>
            {t('hero.title_pre')}<span className="text-[#FAB71A]">{t('hero.title_usa')}</span>{t('hero.title_mid')}<span className="text-[#FAB71A]">{t('hero.title_cmr')}</span>.
          </h1>

          {/* Official Tagline from Prompt */}
          <p className="text-base sm:text-xl text-slate-200 font-normal leading-relaxed mb-8 max-w-2xl">
            {t('hero.subtitle')}
          </p>

          {/* Action CTAs */}
          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-4 mb-12">
            <a
              href="#guide-adresse"
              className="inline-flex items-center justify-center gap-2.5 px-6 py-4 rounded-xl bg-[#FAB71A] hover:bg-[#f5aa0c] text-[#0B2A63] font-black text-sm uppercase tracking-wider transition-all shadow-lg hover:shadow-xl cursor-pointer"
            >
              <span>{t('hero.cta_guide')}</span>
              <ArrowRight size={18} />
            </a>

            <button
              type="button"
              onClick={onOpenNotifyModal}
              className="inline-flex items-center justify-center gap-2 px-6 py-4 rounded-xl bg-white/15 hover:bg-white/25 text-white font-bold text-sm uppercase tracking-wider border border-white/20 transition-all backdrop-blur-sm cursor-pointer"
            >
              <span>{t('hero.cta_notify')}</span>
            </button>
          </div>

          {/* 4 Trust Markers */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 pt-6 border-t border-white/10 text-white/90 text-xs">
            <div className="flex items-center gap-2">
              <Clock size={16} className="text-[#FAB71A] shrink-0" />
              <div>
                <span className="font-bold block text-white">{t('hero.stat_air')}</span>
                <span className="text-white/60">{t('hero.stat_air_sub')}</span>
              </div>
            </div>

            <div className="flex items-center gap-2">
              <MapPin size={16} className="text-[#FAB71A] shrink-0" />
              <div>
                <span className="font-bold block text-white">{t('hero.stat_hub')}</span>
                <span className="text-white/60">{t('hero.stat_hub_sub')}</span>
              </div>
            </div>

            <div className="flex items-center gap-2">
              <ShieldCheck size={16} className="text-[#FAB71A] shrink-0" />
              <div>
                <span className="font-bold block text-white">{t('hero.stat_secure')}</span>
                <span className="text-white/60">{t('hero.stat_secure_sub')}</span>
              </div>
            </div>

            <div className="flex items-center gap-2">
              <ShoppingBag size={16} className="text-[#FAB71A] shrink-0" />
              <div>
                <span className="font-bold block text-white">{t('hero.stat_assisted')}</span>
                <span className="text-white/60">{t('hero.stat_assisted_sub')}</span>
              </div>
            </div>
          </div>

        </div>
      </div>
    </section>
  );
};
