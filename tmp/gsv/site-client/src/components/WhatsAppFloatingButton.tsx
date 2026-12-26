import React from 'react';
import { MessageSquare } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const WhatsAppFloatingButton: React.FC = () => {
  const { lang } = useLanguage();

  return (
    <aside aria-label="Support WhatsApp" className="fixed bottom-6 right-6 z-40 group flex items-center">
      <div className="mr-3 px-3.5 py-1.5 rounded-xl bg-white shadow-lg border border-slate-200 text-slate-800 text-xs font-bold hidden sm:flex items-center gap-1.5 pointer-events-none opacity-0 group-hover:opacity-100 transition-opacity">
        <span>{lang === 'FR' ? 'Besoin d\'aide ? Écrivez-nous' : 'Need help? Chat with us'}</span>
      </div>

      <a
        href="https://wa.me/12025285958?text=Hello%20GSV%20Business%20Solutions%2C%20I%20would%20like%20information%20regarding%20shipping%20services%20to%20Cameroon."
        target="_blank"
        rel="noopener noreferrer"
        aria-label="Contact GSV Business Solutions on WhatsApp"
        className="w-14 h-14 rounded-full bg-[#25D366] hover:bg-[#20ba59] text-white flex items-center justify-center shadow-xl hover:scale-105 transition-all focus:outline-none focus:ring-4 focus:ring-[#25D366]/30 cursor-pointer"
      >
        <MessageSquare size={28} />
      </a>
    </aside>
  );
};
