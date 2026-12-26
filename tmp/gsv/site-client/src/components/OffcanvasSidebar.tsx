import React from 'react';
import { X, MapPin, Phone, Mail, MessageSquare } from 'lucide-react';
import { Logo } from './Logo';
import { useLanguage } from '../context/LanguageContext';
import {
  heroAirCargo,
  warehouseHandling,
  deliveryCameroon,
} from '../assets/images';

interface OffcanvasSidebarProps {
  isOpen: boolean;
  onClose: () => void;
}

export const OffcanvasSidebar: React.FC<OffcanvasSidebarProps> = ({ isOpen, onClose }) => {
  const { lang } = useLanguage();

  if (!isOpen) return null;

  const galleryImages = [
    { src: heroAirCargo, title: lang === 'FR' ? 'Fret Aérien Express' : 'Express Air Cargo' },
    { src: warehouseHandling, title: lang === 'FR' ? 'Entrepôt Washington DC' : 'Washington DC Hub' },
    { src: deliveryCameroon, title: lang === 'FR' ? 'Livraison Douala' : 'Douala Delivery' },
  ];

  return (
    <div className="fixed inset-0 z-50 flex justify-end">
      {/* Backdrop */}
      <div 
        className="fixed inset-0 bg-slate-900/70 backdrop-blur-xs transition-opacity duration-300"
        onClick={onClose}
      />

      {/* Drawer */}
      <div className="relative w-full max-w-[420px] bg-[#061838] text-white h-full shadow-2xl p-8 overflow-y-auto flex flex-col justify-between z-10">
        <div>
          {/* Header */}
          <div className="flex justify-between items-center mb-8 border-b border-white/10 pb-5">
            <Logo variant="light" />
            <button 
              onClick={onClose}
              className="w-9 h-9 rounded-full bg-white/10 hover:bg-[#FAB71A] hover:text-[#0B2A63] flex items-center justify-center transition-colors cursor-pointer text-white"
              aria-label={lang === 'FR' ? 'Fermer' : 'Close'}
            >
              <X size={18} />
            </button>
          </div>

          {/* About Us */}
          <div className="mb-8">
            <h4 className="text-sm font-bold uppercase tracking-wider text-[#FAB71A] mb-2">
              {lang === 'FR' ? 'Liaison USA - Cameroun' : 'USA - Cameroon Route'}
            </h4>
            <p className="text-slate-300 text-xs leading-relaxed">
              {lang === 'FR'
                ? 'GSV Business Solutions relie les États-Unis d\'Amérique et le Cameroun avec rapidité, sécurité et fiabilité. Hub de réception à Washington DC, départs hebdomadaires vers Douala et Yaoundé.'
                : 'GSV Business Solutions connects the United States of America to Cameroon with Speed, Security, and Reliability. Receiving hub in Washington DC, weekly scheduled departures to Douala and Yaounde.'}
            </p>
          </div>

          {/* Contact Details */}
          <div className="mb-8 p-4 rounded-xl bg-white/5 border border-white/10 space-y-3 text-xs">
            <h4 className="text-xs font-bold uppercase tracking-wider text-white">
              {lang === 'FR' ? 'Hub Logistique Washington DC' : 'Washington DC Logistics Hub'}
            </h4>
            <div className="flex items-start gap-2.5 text-slate-300">
              <MapPin size={15} className="text-[#FAB71A] shrink-0 mt-0.5" />
              <span>3479 Holmead place NW, Washington DC 20010, USA</span>
            </div>
            <div className="flex items-center gap-2.5 text-slate-300">
              <Phone size={14} className="text-[#FAB71A] shrink-0" />
              <a href="tel:+12025285958" className="hover:text-white font-mono">
                +1 (202) 528-5958
              </a>
            </div>
            <div className="flex items-center gap-2.5 text-slate-300">
              <Mail size={14} className="text-[#FAB71A] shrink-0" />
              <a href="mailto:hello@gsvbs.com" className="hover:text-white font-mono">
                hello@gsvbs.com
              </a>
            </div>
          </div>

          {/* Gallery of Operations */}
          <div className="mb-8">
            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400 mb-3">
              {lang === 'FR' ? 'Nos Opérations en Images' : 'Operations Gallery'}
            </h4>
            <div className="grid grid-cols-2 gap-2.5">
              {galleryImages.map((img, idx) => (
                <div
                  key={idx}
                  className={`relative rounded-lg overflow-hidden border border-white/10 group ${
                    idx === 0 ? 'col-span-2 aspect-[16/9]' : 'aspect-[4/3]'
                  }`}
                >
                  <img 
                    src={img.src} 
                    alt={img.title} 
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                    referrerPolicy="no-referrer"
                  />
                  <div className="absolute inset-0 bg-[#061838]/60 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center p-2 text-center">
                    <span className="text-[11px] font-bold text-white">{img.title}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* WhatsApp Direct CTA */}
        <div className="pt-6 border-t border-white/10">
          <a
            href="https://wa.me/12025285958?text=Hello%20GSV%2C%20I%20would%20like%20information%20regarding%20shipments%20to%20Cameroon."
            target="_blank"
            rel="noopener noreferrer"
            className="w-full py-3.5 px-4 rounded-xl bg-[#25D366] hover:bg-[#20ba59] text-white font-bold text-xs uppercase tracking-wider flex items-center justify-center gap-2 shadow-lg transition-colors"
          >
            <MessageSquare size={16} />
            <span>{lang === 'FR' ? 'Contacter sur WhatsApp (+1 202 528-5958)' : 'Chat on WhatsApp (+1 202 528-5958)'}</span>
          </a>
        </div>
      </div>
    </div>
  );
};
