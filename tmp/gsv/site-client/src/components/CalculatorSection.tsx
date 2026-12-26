import React, { useState } from 'react';
import { Calculator, Plane, CheckCircle, ArrowRight } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

interface CalculatorSectionProps {
  onBookShipping: (details: {
    mode: string;
    weight: number;
    unit: string;
    goodsType: string;
    city: string;
    totalUSD: number;
    totalXAF: number;
  }) => void;
}

export const CalculatorSection: React.FC<CalculatorSectionProps> = ({ onBookShipping }) => {
  const { t, lang } = useLanguage();
  const [weightUnit, setWeightUnit] = useState<'kg' | 'lbs'>('kg');
  const [weight, setWeight] = useState<number>(5);
  const [goodsType, setGoodsType] = useState<'general' | 'electronics' | 'cosmetics' | 'autoparts'>('general');
  const [destinationCity, setDestinationCity] = useState<'douala' | 'yaounde' | 'other'>('douala');
  const [needHomeDelivery, setNeedHomeDelivery] = useState<boolean>(false);

  // Exchange rate USD to XAF (approx 620 FCFA per USD)
  const USD_TO_XAF = 620;

  // Air cargo rate calculations
  const estimatedDays = lang === 'FR' ? '5 à 7 jours ouvrés' : '5 to 7 business days';
  const weightInKg = weightUnit === 'kg' ? weight : weight * 0.453592;
  let ratePerKg = 15;

  if (goodsType === 'electronics') {
    ratePerKg = 18;
  } else if (goodsType === 'cosmetics') {
    ratePerKg = 16;
  } else if (goodsType === 'autoparts') {
    ratePerKg = 15;
  }

  const billedKg = Math.max(weightInKg, 1);
  let totalUSD = Math.round(billedKg * ratePerKg);

  if (destinationCity === 'other') {
    totalUSD += 25;
  }
  if (needHomeDelivery) {
    totalUSD += 15;
  }

  const totalXAF = Math.round(totalUSD * USD_TO_XAF);

  const handleBook = () => {
    onBookShipping({
      mode: t('calc.mode_air'),
      weight,
      unit: weightUnit,
      goodsType,
      city: destinationCity === 'douala' ? 'Douala' : destinationCity === 'yaounde' ? 'Yaoundé' : 'Autre ville Cameroun',
      totalUSD,
      totalXAF,
    });
  };

  return (
    <section id="calculateur" className="py-20 bg-slate-900 text-white relative overflow-hidden">
      {/* Background Accent */}
      <div className="absolute top-0 right-0 w-96 h-96 bg-[#FAB71A]/10 rounded-full blur-3xl pointer-events-none" />
      <div className="absolute bottom-0 left-0 w-96 h-96 bg-[#0E387A]/30 rounded-full blur-3xl pointer-events-none" />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-14">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-white/10 text-[#FAB71A] text-xs font-bold tracking-wide uppercase mb-3">
            <Calculator size={14} />
            <span>{t('calc.badge')}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold tracking-tight text-white">
            {t('calc.title')}
          </h2>
          <p className="mt-4 text-base sm:text-lg text-slate-300">
            {t('calc.desc')}
          </p>
        </div>

        {/* Calculator Main Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-stretch">
          
          {/* Controls Column */}
          <div className="lg:col-span-7 bg-slate-800/90 rounded-2xl p-6 sm:p-8 border border-slate-700 shadow-xl backdrop-blur-sm">
            <h3 className="text-lg font-bold text-white mb-6 flex items-center gap-2">
              <span className="w-2.5 h-2.5 rounded-full bg-[#FAB71A]" />
              {t('calc.box_title')}
            </h3>

            {/* Mode: Express Air Cargo */}
            <div className="mb-6">
              <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
                {t('calc.step1')}
              </label>
              <div className="p-4 rounded-xl border bg-[#0B2A63] border-[#FAB71A] text-white shadow-md flex items-center justify-between gap-3">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-[#FAB71A] text-[#0B2A63] flex items-center justify-center shrink-0">
                    <Plane size={20} />
                  </div>
                  <div>
                    <div className="font-bold text-sm">{t('calc.mode_air')}</div>
                    <div className="text-xs text-slate-300">{t('calc.mode_air_time')}</div>
                  </div>
                </div>
                <span className="text-[11px] font-semibold text-[#FAB71A] hidden sm:inline">
                  Washington DC &rarr; DLA / YDE
                </span>
              </div>
            </div>

            {/* Type of goods */}
            <div className="mb-6">
              <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
                {t('calc.step2')}
              </label>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                {[
                  { id: 'general', label: t('calc.type_general') },
                  { id: 'electronics', label: t('calc.type_elec') },
                  { id: 'cosmetics', label: t('calc.type_cosm') },
                  { id: 'autoparts', label: t('calc.type_auto') },
                ].map((item) => (
                  <button
                    key={item.id}
                    type="button"
                    onClick={() => setGoodsType(item.id as 'general' | 'electronics' | 'cosmetics' | 'autoparts')}
                    className={`px-3 py-2.5 rounded-lg text-xs font-semibold border transition-all text-left cursor-pointer ${
                      goodsType === item.id
                        ? 'bg-[#FAB71A] text-[#0B2A63] border-[#FAB71A] font-bold shadow-xs'
                        : 'bg-slate-700/60 text-slate-300 border-slate-600 hover:bg-slate-700'
                    }`}
                  >
                    {item.label}
                  </button>
                ))}
              </div>
            </div>

            {/* Weight */}
            <div className="mb-6">
              <div className="flex items-center justify-between mb-2">
                <label className="text-xs font-bold uppercase tracking-wider text-slate-300">
                  {t('calc.step3_weight')}
                </label>
                <div className="flex items-center bg-slate-700 rounded-lg p-0.5 border border-slate-600 text-xs">
                  <button
                    type="button"
                    onClick={() => setWeightUnit('kg')}
                    className={`px-2.5 py-1 rounded font-bold transition-colors cursor-pointer ${
                      weightUnit === 'kg' ? 'bg-[#FAB71A] text-[#0B2A63]' : 'text-slate-300 hover:text-white'
                    }`}
                  >
                    KG
                  </button>
                  <button
                    type="button"
                    onClick={() => setWeightUnit('lbs')}
                    className={`px-2.5 py-1 rounded font-bold transition-colors cursor-pointer ${
                      weightUnit === 'lbs' ? 'bg-[#FAB71A] text-[#0B2A63]' : 'text-slate-300 hover:text-white'
                    }`}
                  >
                    LBS
                  </button>
                </div>
              </div>

              <div className="space-y-3">
                <div className="flex items-center gap-4">
                  <input
                    type="range"
                    min="1"
                    max={50}
                    step="1"
                    value={weight}
                    onChange={(e) => setWeight(Number(e.target.value))}
                    className="w-full accent-[#FAB71A] cursor-pointer"
                  />
                  <div className="w-24 px-3 py-2 rounded-lg bg-slate-700 border border-slate-600 font-mono text-center font-bold text-white text-base">
                    {weight} {weightUnit}
                  </div>
                </div>
                <div className="flex justify-between text-[11px] text-slate-400">
                  <span>1 {weightUnit}</span>
                  <span>25 {weightUnit}</span>
                  <span>50+ {weightUnit}</span>
                </div>
              </div>
            </div>

            {/* Destination in Cameroon & Home Delivery */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
              <div>
                <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
                  {t('calc.step4_city')}
                </label>
                <select
                  value={destinationCity}
                  onChange={(e) => setDestinationCity(e.target.value as any)}
                  className="w-full px-3.5 py-2.5 rounded-lg bg-slate-700 border border-slate-600 text-sm text-white focus:outline-none focus:ring-2 focus:ring-[#FAB71A]"
                >
                  <option value="douala">{t('calc.city_dla')}</option>
                  <option value="yaounde">{t('calc.city_yde')}</option>
                  <option value="other">{t('calc.city_other')}</option>
                </select>
              </div>

              <div>
                <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
                  {lang === 'FR' ? 'Option livraison finale' : 'Final delivery option'}
                </label>
                <label className="flex items-center gap-2.5 p-2.5 rounded-lg bg-slate-700/50 border border-slate-600 cursor-pointer hover:bg-slate-700 text-xs text-slate-300">
                  <input
                    type="checkbox"
                    checked={needHomeDelivery}
                    onChange={(e) => setNeedHomeDelivery(e.target.checked)}
                    className="accent-[#FAB71A] w-4 h-4 rounded cursor-pointer"
                  />
                  <span>{t('calc.home_delivery')}</span>
                </label>
              </div>
            </div>

          </div>

          {/* Result Card Column */}
          <div className="lg:col-span-5 flex flex-col justify-between bg-gradient-to-br from-[#0B2A63] to-[#061838] rounded-2xl p-6 sm:p-8 border border-white/20 shadow-2xl">
            <div>
              <div className="flex items-center justify-between border-b border-white/15 pb-4 mb-6">
                <div>
                  <span className="text-xs uppercase tracking-wider text-white/60 font-semibold block">{t('calc.res_kicker')}</span>
                  <h4 className="text-xl font-bold text-white">{t('calc.res_title')}</h4>
                </div>
                <div className="px-3 py-1 rounded-full bg-[#FAB71A] text-[#0B2A63] font-bold text-xs">
                  {estimatedDays}
                </div>
              </div>

              {/* Big Price Display */}
              <div className="mb-6 p-5 rounded-xl bg-white/5 border border-white/10 text-center">
                <div className="text-4xl sm:text-5xl font-black text-[#FAB71A] font-mono tracking-tight tabular-nums">
                  {totalUSD.toLocaleString()} $
                </div>
                <div className="mt-2 text-xl sm:text-2xl font-bold text-white font-mono tabular-nums">
                  ≈ {totalXAF.toLocaleString()} FCFA
                </div>
                <div className="text-[11px] text-white/60 mt-1">
                  {t('calc.res_note')}
                </div>
              </div>

              {/* Summary Items */}
              <div className="space-y-2.5 text-xs text-slate-200 mb-6">
                <div className="flex justify-between py-1 border-b border-white/10">
                  <span className="text-white/70">{t('calc.sum_mode')}</span>
                  <span className="font-semibold text-white">
                    {t('calc.mode_air')}
                  </span>
                </div>
                <div className="flex justify-between py-1 border-b border-white/10">
                  <span className="text-white/70">{t('calc.sum_weight')}</span>
                  <span className="font-semibold text-white">
                    {weight} {weightUnit}
                  </span>
                </div>
                <div className="flex justify-between py-1 border-b border-white/10">
                  <span className="text-white/70">{t('calc.sum_dest')}</span>
                  <span className="font-semibold text-white">
                    {destinationCity === 'douala' ? 'Douala (Cameroun)' : destinationCity === 'yaounde' ? 'Yaoundé (Cameroun)' : 'Région Cameroun'}
                  </span>
                </div>
                <div className="flex justify-between py-1 border-b border-white/10">
                  <span className="text-white/70">{t('calc.sum_hub')}</span>
                  <span className="font-semibold text-white">Washington DC 20010 (USA)</span>
                </div>
              </div>

              {/* Guarantees */}
              <div className="space-y-1.5 text-[11px] text-white/80">
                <div className="flex items-center gap-2">
                  <CheckCircle size={14} className="text-[#FAB71A] shrink-0" />
                  <span>{t('calc.g1')}</span>
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle size={14} className="text-[#FAB71A] shrink-0" />
                  <span>{t('calc.g2')}</span>
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle size={14} className="text-[#FAB71A] shrink-0" />
                  <span>{t('calc.g3')}</span>
                </div>
              </div>
            </div>

            {/* CTA Book / Reserve */}
            <div className="mt-8 pt-4 border-t border-white/10">
              <button
                type="button"
                onClick={handleBook}
                className="w-full py-4 px-6 rounded-xl bg-[#FAB71A] hover:bg-[#f5aa0c] text-[#0B2A63] font-extrabold text-sm uppercase tracking-wider transition-all flex items-center justify-center gap-2 cursor-pointer shadow-lg hover:shadow-xl group"
              >
                <span>{t('calc.btn_book')}</span>
                <ArrowRight size={17} className="group-hover:translate-x-1 transition-transform" />
              </button>
              <p className="text-center text-[10px] text-white/50 mt-2">
                {t('calc.book_note')}
              </p>
            </div>

          </div>

        </div>

      </div>
    </section>
  );
};
