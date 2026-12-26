import React, { useState, useEffect } from 'react';
import { Mail, Phone, MapPin, Menu, X, ArrowUpRight, Package, MessageSquare, Globe } from 'lucide-react';
import { Logo } from './Logo';
import { useLanguage } from '../context/LanguageContext';

interface HeaderProps {
  onOpenSidebar: () => void;
  onOpenNotifyModal: () => void;
  onOpenQuoteModal: () => void;
}

export const Header: React.FC<HeaderProps> = ({ 
  onOpenSidebar, 
  onOpenNotifyModal,
  onOpenQuoteModal 
}) => {
  const [isScrolled, setIsScrolled] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const { lang, setLang, t } = useLanguage();

  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 35);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const navLinks = [
    { label: t('nav.guide'), href: '#guide-adresse' },
    { label: t('nav.services'), href: '#services' },
    { label: t('nav.calculator'), href: '#calculateur' },
    { label: t('nav.tracking'), href: '#suivi' },
    { label: t('nav.pricing'), href: '#tarifs' },
    { label: t('nav.contact'), href: '#contact' },
  ];

  return (
    <header className="w-full relative z-40">
      {/* Top Info Bar */}
      <div className="bg-[#061838] text-white/80 text-xs py-2 border-b border-white/10 hidden md:block">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between">
          <div className="flex items-center gap-6">
            <span className="flex items-center gap-1.5 text-white/90">
              <MapPin size={13} className="text-[#FAB71A]" />
              <span className="font-medium">{t('top.hub')}</span>
            </span>
            <a 
              href="tel:+12025285958" 
              className="flex items-center gap-1.5 hover:text-[#FAB71A] transition-colors"
            >
              <Phone size={13} className="text-[#FAB71A]" />
              <span className="font-mono">+1 (202) 528-5958</span>
            </a>
          </div>

          <div className="flex items-center gap-5">
            <a 
              href="mailto:hello@gsvbs.com" 
              className="flex items-center gap-1.5 hover:text-[#FAB71A] transition-colors"
            >
              <Mail size={13} className="text-[#FAB71A]" />
              <span className="font-mono">hello@gsvbs.com</span>
            </a>
            <span className="text-white/30">|</span>
            <a 
              href="https://wa.me/12025285958?text=Hello%20GSV%2C%20I%20would%20like%20information%20about%20shipping%20packages%20to%20Cameroon."
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-1.5 text-[#25D366] hover:text-white transition-colors font-semibold"
            >
              <MessageSquare size={13} />
              <span>{t('top.whatsapp')}</span>
            </a>
            <span className="text-white/30">|</span>

            {/* Language Switcher in Top Bar */}
            <div className="flex items-center gap-1 font-bold text-[11px] tracking-wider">
              <Globe size={12} className="text-[#FAB71A] mr-0.5" />
              <button
                type="button"
                onClick={() => setLang('FR')}
                className={`px-1.5 py-0.5 rounded transition-colors cursor-pointer ${
                  lang === 'FR' ? 'text-[#FAB71A] font-extrabold underline' : 'text-white/70 hover:text-white'
                }`}
                title="Passer en Français"
              >
                FR
              </button>
              <span className="text-white/30">/</span>
              <button
                type="button"
                onClick={() => setLang('EN')}
                className={`px-1.5 py-0.5 rounded transition-colors cursor-pointer ${
                  lang === 'EN' ? 'text-[#FAB71A] font-extrabold underline' : 'text-white/70 hover:text-white'
                }`}
                title="Switch to English"
              >
                EN
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Main Nav (Adhering to Top Bar Contract) */}
      <div className={`w-full transition-all duration-300 ${
        isScrolled 
          ? 'fixed top-0 left-0 bg-white/95 backdrop-blur-md shadow-md py-3' 
          : 'bg-white py-4 shadow-2xs'
      }`}>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-3 2xl:gap-8">
          
          {/* Zone 1: Single Brand element */}
          <a href="#hero" className="gsv-logo flex items-center min-w-0">
            <Logo variant="dark" />
          </a>

          {/* Zone 2: Single-line clean text nav links */}
          <nav className="hidden xl:flex items-center gap-4 text-[13px] font-semibold text-[#0B2A63]">
            {navLinks.map((item, idx) => (
              <a 
                key={idx}
                href={item.href}
                className="hover:text-[#FAB71A] transition-colors whitespace-nowrap shrink-0 py-1"
              >
                {item.label}
              </a>
            ))}
          </nav>

          {/* Zone 3: 1 Primary Action + Quick triggers + Language Toggle */}
          <div className="flex items-center gap-2 shrink-0">
            
            {/* Inline Language Segmented Toggle */}
            <div className="flex items-center bg-slate-100 rounded-lg p-0.5 border border-slate-200 text-xs font-bold md:hidden">
              <button
                type="button"
                onClick={() => setLang('FR')}
                className={`px-2 py-1 rounded transition-all cursor-pointer ${
                  lang === 'FR'
                    ? 'bg-[#0B2A63] text-white shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                FR
              </button>
              <button
                type="button"
                onClick={() => setLang('EN')}
                className={`px-2 py-1 rounded transition-all cursor-pointer ${
                  lang === 'EN'
                    ? 'bg-[#0B2A63] text-white shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                EN
              </button>
            </div>

            <button
              onClick={onOpenNotifyModal}
              className="hidden sm:inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-[#0B2A63] text-white hover:bg-[#15459E] font-bold text-[11px] uppercase tracking-wide transition-all shadow-xs cursor-pointer"
            >
              <Package size={14} className="text-[#FAB71A]" />
              <span className="whitespace-nowrap">{t('nav.notify')}</span>
            </button>

            <button
              onClick={onOpenQuoteModal}
              className="hidden sm:inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-[#FAB71A] text-[#0B2A63] hover:bg-[#f5aa0c] font-black text-[11px] uppercase tracking-wide transition-all shadow-sm cursor-pointer"
            >
              <span className="whitespace-nowrap">{t('nav.quote')}</span>
              <ArrowUpRight size={14} />
            </button>

            {/* Sidebar trigger */}
            <button
              onClick={onOpenSidebar}
              className="w-10 h-10 rounded-lg border border-slate-200 hidden sm:flex items-center justify-center hover:bg-slate-100 transition-colors p-2 text-slate-700 cursor-pointer"
              title={t('nav.menu')}
              aria-label={t('nav.menu')}
            >
              <div className="grid grid-cols-3 gap-1 w-4 h-4">
                {[...Array(9)].map((_, i) => (
                  <span key={i} className="w-1 h-1 bg-[#0B2A63] rounded-full" />
                ))}
              </div>
            </button>

            {/* Mobile menu trigger */}
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="xl:hidden w-10 h-10 rounded-lg bg-[#0B2A63] text-white flex items-center justify-center hover:bg-[#15459E] transition-colors"
              aria-label="Menu Mobile"
            >
              {mobileMenuOpen ? <X size={20} /> : <Menu size={20} />}
            </button>
          </div>

        </div>

        {/* Mobile Drawer Menu */}
        {mobileMenuOpen && (
          <div className="xl:hidden bg-white border-t border-slate-100 px-6 py-5 shadow-2xl animate-fadeIn">
            {/* Mobile Language Switcher */}
            <div className="flex items-center justify-between pb-3 mb-3 border-b border-slate-100">
              <span className="text-xs font-bold text-slate-500 uppercase tracking-wider flex items-center gap-1.5">
                <Globe size={14} />
                <span>Langue / Language</span>
              </span>
              <div className="flex items-center gap-1 bg-slate-100 p-0.5 rounded-lg border border-slate-200">
                <button
                  type="button"
                  onClick={() => setLang('FR')}
                  className={`px-3 py-1 rounded text-xs font-bold transition-all ${
                    lang === 'FR' ? 'bg-[#0B2A63] text-white' : 'text-slate-600'
                  }`}
                >
                  Français
                </button>
                <button
                  type="button"
                  onClick={() => setLang('EN')}
                  className={`px-3 py-1 rounded text-xs font-bold transition-all ${
                    lang === 'EN' ? 'bg-[#0B2A63] text-white' : 'text-slate-600'
                  }`}
                >
                  English
                </button>
              </div>
            </div>

            <div className="space-y-3 mb-6">
              {navLinks.map((item, idx) => (
                <a
                  key={idx}
                  href={item.href}
                  onClick={() => setMobileMenuOpen(false)}
                  className="block text-sm font-bold text-[#0B2A63] hover:text-[#FAB71A] py-2 border-b border-slate-100"
                >
                  {item.label}
                </a>
              ))}
            </div>

            <div className="flex flex-col gap-2.5 pt-2">
              <button
                onClick={() => { setMobileMenuOpen(false); onOpenNotifyModal(); }}
                className="w-full py-3 rounded-lg bg-[#0B2A63] text-white font-bold text-xs uppercase tracking-wider text-center"
              >
                {t('nav.notify')}
              </button>
              <button
                onClick={() => { setMobileMenuOpen(false); onOpenQuoteModal(); }}
                className="w-full py-3 rounded-lg bg-[#FAB71A] text-[#0B2A63] font-black text-xs uppercase tracking-wider text-center"
              >
                {t('nav.quote')}
              </button>
            </div>
          </div>
        )}

      </div>
    </header>
  );
};
