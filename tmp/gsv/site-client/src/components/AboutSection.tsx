import React from 'react';
import { ShieldCheck, Clock, MapPin, CheckCircle2, ArrowRight, Award, Users } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { deliveryCameroon } from '../assets/images';

interface AboutSectionProps {
  onDiscoverClick: () => void;
}

export const AboutSection: React.FC<AboutSectionProps> = ({ onDiscoverClick }) => {
  const { t } = useLanguage();

  return (
    <section id="about" className="py-24 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          {/* Left Column: Authentic Photography & Badge */}
          <div className="lg:col-span-6 relative">
            <div className="relative rounded-2xl overflow-hidden shadow-2xl border border-slate-200 aspect-[4/3]">
              <img
                src={deliveryCameroon}
                alt="Secure delivery in Cameroon by GSV Business Solutions"
                className="w-full h-full object-cover object-center"
                referrerPolicy="no-referrer"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-[#061838]/80 via-transparent to-transparent" />
              
              <div className="absolute bottom-5 left-5 right-5 text-white">
                <span className="text-xs font-mono uppercase tracking-wider text-[#FAB71A] font-bold block mb-1">
                  {t('about.card_agency')}
                </span>
                <p className="text-sm font-semibold text-white/95 leading-snug">
                  {t('about.card_text')}
                </p>
              </div>
            </div>

            {/* Floating Trust Card */}
            <div className="absolute -bottom-6 -right-4 sm:-bottom-8 sm:-right-6 bg-[#0B2A63] text-white p-5 rounded-2xl shadow-xl border-2 border-white max-w-xs hidden sm:block">
              <div className="flex items-center gap-3 mb-2">
                <div className="w-10 h-10 rounded-xl bg-[#FAB71A] text-[#0B2A63] flex items-center justify-center font-black">
                  <Award size={20} />
                </div>
                <div>
                  <div className="text-sm font-bold">{t('about.badge_title')}</div>
                  <div className="text-[11px] text-white/70">USA &rarr; Cameroon</div>
                </div>
              </div>
              <p className="text-xs text-slate-200">
                {t('about.badge_desc')}
              </p>
            </div>
          </div>

          {/* Right Column: Mission and Content */}
          <div className="lg:col-span-6">
            <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
              <Users size={14} className="text-[#FAB71A]" />
              <span>{t('about.badge')}</span>
            </div>

            <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight leading-tight mb-6">
              {t('about.title')}
            </h2>

            <p className="text-base text-slate-600 leading-relaxed mb-6">
              {t('about.desc')}
            </p>

            {/* Core Values Strip */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-8">
              <div className="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-200/80">
                <ShieldCheck size={20} className="text-emerald-600 shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-slate-900">{t('about.v1_title')}</h4>
                  <p className="text-xs text-slate-500 mt-0.5">{t('about.v1_desc')}</p>
                </div>
              </div>

              <div className="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-200/80">
                <Clock size={20} className="text-[#0B2A63] shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-slate-900">{t('about.v2_title')}</h4>
                  <p className="text-xs text-slate-500 mt-0.5">{t('about.v2_desc')}</p>
                </div>
              </div>

              <div className="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-200/80">
                <MapPin size={20} className="text-[#FAB71A] shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-slate-900">{t('about.v3_title')}</h4>
                  <p className="text-xs text-slate-500 mt-0.5">{t('about.v3_desc')}</p>
                </div>
              </div>

              <div className="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-200/80">
                <CheckCircle2 size={20} className="text-emerald-600 shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-slate-900">{t('about.v4_title')}</h4>
                  <p className="text-xs text-slate-500 mt-0.5">{t('about.v4_desc')}</p>
                </div>
              </div>
            </div>

            {/* Action CTA */}
            <div className="flex flex-col sm:flex-row items-center gap-4">
              <a
                href="#guide-adresse"
                className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl bg-[#0B2A63] hover:bg-[#15459E] text-white font-bold text-xs uppercase tracking-wider transition-all shadow-sm"
              >
                <span>{t('about.cta_use')}</span>
                <ArrowRight size={16} />
              </a>

              <a
                href="tel:+12025285958"
                className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold text-xs uppercase tracking-wider transition-colors"
              >
                <span>{t('about.cta_call')}</span>
              </a>
            </div>

          </div>

        </div>
      </div>
    </section>
  );
};
