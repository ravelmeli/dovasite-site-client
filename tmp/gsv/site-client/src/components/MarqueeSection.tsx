import React from 'react';
import { Plane, Star, ShieldCheck } from 'lucide-react';

export const MarqueeSection: React.FC = () => {
  const track1 = [
    'GSV BUSINESS SOLUTIONS',
    'USA AT YOUR DOOR STEP',
    'LIAISON USA - CAMEROUN',
    'FRET AÉRIEN EXPRESS 5-7 JOURS',
    'DOUALA & YAOUNDÉ',
  ];

  const track2 = [
    'WASHINGTON DC 20010',
    'LIVRAISON 100% SÉCURISÉE',
    'STOCKAGE & CONSOLIDATION GRATUITE',
    'ACHATS ASSISTÉS AMAZON & APPLE',
    'RAPIDITÉ & FIABILITÉ GARANTIE',
  ];

  return (
    <div className="bg-[#061838] py-8 sm:py-10 overflow-hidden border-y border-white/10 space-y-3">
      {/* Track 1: Left */}
      <div className="overflow-hidden">
        <div className="animate-marquee-left flex items-center whitespace-nowrap">
          {[...track1, ...track1, ...track1].map((text, i) => (
            <div key={i} className="flex items-center gap-6 sm:gap-10 mr-6 sm:mr-10">
              <span className="text-2xl sm:text-4xl font-extrabold uppercase tracking-tight text-white/90 font-mono">
                {text}
              </span>
              <span className="w-6 h-6 rounded-full bg-[#FAB71A] text-[#0B2A63] flex items-center justify-center font-bold text-xs shrink-0">
                ★
              </span>
            </div>
          ))}
        </div>
      </div>

      {/* Track 2: Right */}
      <div className="overflow-hidden">
        <div className="animate-marquee-right flex items-center whitespace-nowrap">
          {[...track2, ...track2, ...track2].map((text, i) => (
            <div key={i} className="flex items-center gap-6 sm:gap-10 mr-6 sm:mr-10">
              <span className="text-2xl sm:text-4xl font-extrabold uppercase tracking-tight text-transparent bg-clip-text bg-gradient-to-r from-[#FAB71A] via-white to-[#FAB71A] font-mono">
                {text}
              </span>
              <Plane size={18} className="text-[#FAB71A] shrink-0" />
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
