import React from 'react';
import { Mail, Phone, MapPin, MessageSquare, ArrowUp } from 'lucide-react';
import { Logo } from './Logo';
import { useLanguage } from '../context/LanguageContext';

export const FooterSection: React.FC = () => {
  const { t } = useLanguage();

  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <footer className="bg-[#061838] text-white pt-16 pb-12 border-t border-white/10">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Main Footer Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-10 lg:gap-8 pb-12 border-b border-white/10">
          
          {/* Col 1: Brand & Presentation */}
          <div className="lg:col-span-4 space-y-4">
            <Logo variant="light" />
            <p className="text-xs text-slate-300 leading-relaxed pr-4">
              {t('footer.mission')}
            </p>
            <div className="pt-2 flex items-center gap-2 text-xs text-[#FAB71A] font-bold">
              <span>★</span>
              <span>USA AT YOUR DOOR STEP</span>
              <span>★</span>
            </div>
          </div>

          {/* Col 2: Hub Washington DC */}
          <div className="lg:col-span-3 space-y-3 text-xs">
            <h4 className="text-sm font-bold uppercase tracking-wider text-white border-b border-white/10 pb-2">
              {t('footer.hub_title')}
            </h4>
            <div className="flex items-start gap-2.5 text-slate-300">
              <MapPin size={16} className="text-[#FAB71A] shrink-0 mt-0.5" />
              <div>
                <strong className="text-white block">GSV Business Solutions</strong>
                <span>3479 Holmead place NW</span><br />
                <span>Washington DC 20010</span><br />
                <span>District of Columbia, USA</span>
              </div>
            </div>
            <div className="pt-2 text-[11px] text-slate-400">
              {t('contact.hub_hours')}
            </div>
          </div>

          {/* Col 3: Agences Cameroun & Contact */}
          <div className="lg:col-span-3 space-y-3 text-xs">
            <h4 className="text-sm font-bold uppercase tracking-wider text-white border-b border-white/10 pb-2">
              {t('footer.cmr_title')}
            </h4>
            <div className="space-y-2 text-slate-300">
              <div className="flex items-center gap-2">
                <Phone size={14} className="text-[#FAB71A]" />
                <a href="tel:+12025285958" className="hover:text-white font-mono transition-colors">
                  +1 (202) 528-5958
                </a>
              </div>
              <div className="flex items-center gap-2">
                <Mail size={14} className="text-[#FAB71A]" />
                <a href="mailto:hello@gsvbs.com" className="hover:text-white font-mono transition-colors">
                  hello@gsvbs.com
                </a>
              </div>
              <div className="pt-2 text-slate-300">
                <strong className="text-white block">Douala (DLA) :</strong> Agence Bonapriso & Akwa
              </div>
              <div className="text-slate-300">
                <strong className="text-white block">Yaoundé (YDE) :</strong> Agence Bastos & Centre
              </div>
            </div>
          </div>

          {/* Col 4: Liens Rapides */}
          <div className="lg:col-span-2 space-y-2 text-xs">
            <h4 className="text-sm font-bold uppercase tracking-wider text-white border-b border-white/10 pb-2">
              {t('footer.nav_title')}
            </h4>
            <ul className="space-y-2 text-slate-300 font-medium">
              <li>
                <a href="#guide-adresse" className="hover:text-[#FAB71A] transition-colors">
                  {t('nav.guide')}
                </a>
              </li>
              <li>
                <a href="#services" className="hover:text-[#FAB71A] transition-colors">
                  {t('nav.services')}
                </a>
              </li>
              <li>
                <a href="#calculateur" className="hover:text-[#FAB71A] transition-colors">
                  {t('nav.calculator')}
                </a>
              </li>
              <li>
                <a href="#suivi" className="hover:text-[#FAB71A] transition-colors">
                  {t('nav.tracking')}
                </a>
              </li>
              <li>
                <a href="#tarifs" className="hover:text-[#FAB71A] transition-colors">
                  {t('nav.pricing')}
                </a>
              </li>
              <li>
                <a href="#contact" className="hover:text-[#FAB71A] transition-colors">
                  {t('nav.contact')}
                </a>
              </li>
            </ul>
          </div>

        </div>

        {/* Bottom Bar */}
        <div className="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-400">
          <div>
            &copy; {new Date().getFullYear()} GSV Business Solutions. {t('footer.rights')}
          </div>
          
          <div className="flex items-center gap-4">
            <a
              href="https://wa.me/12025285958"
              target="_blank"
              rel="noopener noreferrer"
              className="hover:text-[#25D366] transition-colors flex items-center gap-1.5"
            >
              <MessageSquare size={14} className="text-[#25D366]" />
              <span>{t('footer.wa')}</span>
            </a>
            <span className="text-slate-600">·</span>
            <button
              onClick={scrollToTop}
              className="hover:text-white transition-colors flex items-center gap-1 cursor-pointer"
            >
              <span>{t('footer.top')}</span>
              <ArrowUp size={13} />
            </button>
          </div>
        </div>

      </div>
    </footer>
  );
};
