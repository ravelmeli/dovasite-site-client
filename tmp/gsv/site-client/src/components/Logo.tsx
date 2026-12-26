import React from 'react';

interface LogoProps {
  className?: string;
  variant?: 'light' | 'dark';
  showTagline?: boolean;
}

export const Logo: React.FC<LogoProps> = ({ 
  className = '', 
  variant = 'dark',
  showTagline = true 
}) => {
  const isLight = variant === 'light';

  return (
    <div className={`flex items-center gap-3 select-none ${className}`}>
      {/* Visual Emblem */}
      <div className="relative w-11 h-11 shrink-0 flex items-center justify-center rounded-full bg-white shadow-sm border border-slate-200/80 p-0.5">
        <svg viewBox="0 0 100 100" className="w-full h-full" fill="none" xmlns="http://www.w3.org/2000/svg">
          {/* Globe circle background */}
          <circle cx="50" cy="50" r="46" fill="#F0F7FF" stroke="#0B2A63" strokeWidth="2.5" />
          
          {/* Globe latitude & longitude lines */}
          <path d="M50 4 C28 20 28 80 50 96" stroke="#93C5FD" strokeWidth="1.2" strokeDasharray="2 2" />
          <path d="M50 4 C72 20 72 80 50 96" stroke="#93C5FD" strokeWidth="1.2" strokeDasharray="2 2" />
          <line x1="4" y1="50" x2="96" y2="50" stroke="#93C5FD" strokeWidth="1.2" strokeDasharray="2 2" />
          <path d="M12 28 Q50 40 88 28" stroke="#93C5FD" strokeWidth="1.2" strokeDasharray="2 2" />
          <path d="M12 72 Q50 60 88 72" stroke="#93C5FD" strokeWidth="1.2" strokeDasharray="2 2" />

          {/* Airplane crossing globe */}
          <g transform="translate(18, 12) rotate(15)">
            <path 
              d="M10 28 L46 16 L62 21 L56 26 L38 24 L26 36 L30 38 L22 41 L14 36 L12 28 Z" 
              fill="#0B2A63" 
            />
            {/* Wing details */}
            <path d="M34 20 L24 6 L20 8 L27 22 Z" fill="#16A34A" />
            <path d="M38 25 L34 38 L30 38 L32 26 Z" fill="#FAB71A" />
          </g>

          {/* GSV Monogram badge in bottom half */}
          <rect x="14" y="56" width="72" height="26" rx="6" fill="#0B2A63" />
          <text x="50" y="74" textAnchor="middle" fill="#FFFFFF" fontSize="15" fontWeight="900" fontFamily="sans-serif" letterSpacing="1">
            GSV
          </text>
          <text x="50" y="80" textAnchor="middle" fill="#FAB71A" fontSize="4.5" fontWeight="700" letterSpacing="0.5">
            BUSINESS
          </text>
        </svg>
      </div>

      {/* Brand Text */}
      <div className="flex flex-col">
        <div className="flex items-center gap-1.5 leading-none">
          <span className={`text-xl font-extrabold tracking-tight ${isLight ? 'text-white' : 'text-[#0B2A63]'}`}>
            GSV
          </span>
          <span className={`text-sm font-bold uppercase tracking-wider ${isLight ? 'text-[#FAB71A]' : 'text-[#0B2A63]'}`}>
            Business Solutions
          </span>
        </div>
        {showTagline && (
          <span className={`text-[10px] font-semibold tracking-wider uppercase mt-1 ${isLight ? 'text-white/70' : 'text-slate-500'}`}>
            USA at your door step
          </span>
        )}
      </div>
    </div>
  );
};
