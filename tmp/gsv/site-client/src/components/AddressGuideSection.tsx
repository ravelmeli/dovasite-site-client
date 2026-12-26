import React, { useState } from 'react';
import { Copy, Check, Info, Package, MessageSquare } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

interface AddressGuideSectionProps {
  onOpenNotifyModal: () => void;
}

export const AddressGuideSection: React.FC<AddressGuideSectionProps> = ({ onOpenNotifyModal }) => {
  const { t, lang } = useLanguage();
  const [recipientName, setRecipientName] = useState('Jean Dupont');
  const [recipientPhone, setRecipientPhone] = useState('699 12 34 56');
  const [selectedCity, setSelectedCity] = useState<'DLA' | 'YDE' | 'BAF' | 'KBI'>('DLA');
  const [copiedKey, setCopiedKey] = useState<string | null>(null);
  const [allCopied, setAllCopied] = useState(false);

  const cityLabels: Record<'DLA' | 'YDE' | 'BAF' | 'KBI', { code: string; label: string }> = {
    DLA: { code: 'DLA', label: 'Douala (DLA)' },
    YDE: { code: 'YDE', label: 'Yaoundé (YDE)' },
    BAF: { code: 'BAF', label: 'Bafoussam (BAF)' },
    KBI: { code: 'KBI', label: 'Kribi (KBI)' },
  };

  const addressLine2 = `+237 ${recipientPhone.trim() || '6XX XXX XXX'} ${cityLabels[selectedCity].code}`;

  const addressFields = [
    {
      key: 'name',
      label: t('guide.step1_label'),
      fieldTitle: 'Nom / Last Name',
      value: 'GSV Business solutions',
      instruction: t('guide.step1_instr'),
    },
    {
      key: 'firstname',
      label: t('guide.step2_label'),
      fieldTitle: 'Prénom / First Name',
      value: recipientName || (lang === 'FR' ? 'Nom et prénom du destinataire' : 'Recipient full name'),
      instruction: t('guide.step2_instr'),
    },
    {
      key: 'address1',
      label: t('guide.step3_label'),
      fieldTitle: 'Adresse / Street address',
      value: '3479 Holmead place NW, Washington DC 20010',
      instruction: t('guide.step3_instr'),
    },
    {
      key: 'address2',
      label: t('guide.step4_label'),
      fieldTitle: 'Apt, Suite, Complément',
      value: addressLine2,
      instruction: t('guide.step4_instr'),
    },
    {
      key: 'zipCity',
      label: t('guide.step5_label'),
      fieldTitle: 'City / ZIP Code',
      value: '20010 - Washington DC',
      instruction: t('guide.step5_instr'),
    },
    {
      key: 'region',
      label: t('guide.step6_label'),
      fieldTitle: 'State / Province',
      value: 'DC (District of Columbia)',
      instruction: t('guide.step6_instr'),
    },
    {
      key: 'phone',
      label: t('guide.step7_label'),
      fieldTitle: 'Phone number',
      value: '+1 (202) 528-5958',
      instruction: t('guide.step7_instr'),
    },
  ];

  const handleCopy = (key: string, value: string) => {
    navigator.clipboard.writeText(value);
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 2200);
  };

  const handleCopyAll = () => {
    const fullText = `GSV Business solutions
${recipientName || 'Nom du destinataire'}
3479 Holmead place NW
${addressLine2}
Washington DC 20010
District of Columbia (DC)
USA
Tel: +1 (202) 528-5958`;
    navigator.clipboard.writeText(fullText);
    setAllCopied(true);
    setTimeout(() => setAllCopied(false), 2500);
  };

  return (
    <section id="guide-adresse" className="py-20 bg-gradient-to-b from-white to-slate-50 border-y border-slate-200/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-14">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
            <Package size={14} className="text-[#FAB71A]" />
            <span>{t('guide.badge')}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight">
            {t('guide.title')}
          </h2>
          <p className="mt-4 text-base sm:text-lg text-slate-600">
            {t('guide.subtitle')}
          </p>
        </div>

        {/* Interactive Customizer Panel */}
        <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-5 sm:p-7 mb-10">
          <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-6 pb-6 border-b border-slate-100">
            <div>
              <h3 className="text-lg font-bold text-[#0B2A63] flex items-center gap-2">
                <span className="w-6 h-6 rounded-full bg-[#FAB71A] text-[#0B2A63] inline-flex items-center justify-center text-xs font-black">
                  ★
                </span>
                {t('guide.box_title')}
              </h3>
              <p className="text-sm text-slate-500 mt-1">
                {t('guide.box_desc')}
              </p>
            </div>

            <button
              onClick={handleCopyAll}
              className={`inline-flex items-center gap-2 px-5 py-2.5 rounded-lg text-sm font-bold transition-all shadow-sm shrink-0 cursor-pointer ${
                allCopied
                  ? 'bg-emerald-600 text-white ring-2 ring-emerald-500'
                  : 'bg-[#0B2A63] text-white hover:bg-[#15459E]'
              }`}
            >
              {allCopied ? <Check size={16} /> : <Copy size={16} />}
              <span>{allCopied ? t('guide.copied_all') : t('guide.copy_all')}</span>
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 pt-6">
            <div>
              <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                {t('guide.lbl_name')}
              </label>
              <input
                type="text"
                value={recipientName}
                onChange={(e) => setRecipientName(e.target.value)}
                placeholder="Ex: Alain Fotso, Amina Bello..."
                className="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63] focus:border-transparent"
              />
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                {t('guide.lbl_phone')}
              </label>
              <div className="flex items-center">
                <span className="px-3 py-2.5 bg-slate-100 border border-r-0 border-slate-300 text-slate-600 text-sm font-semibold rounded-l-lg">
                  +237
                </span>
                <input
                  type="text"
                  value={recipientPhone}
                  onChange={(e) => setRecipientPhone(e.target.value)}
                  placeholder="699 00 00 00"
                  className="w-full px-3.5 py-2.5 rounded-r-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63] focus:border-transparent font-mono"
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                {t('guide.lbl_city')}
              </label>
              <div className="grid grid-cols-2 gap-2">
                {(['DLA', 'YDE', 'BAF', 'KBI'] as const).map((cityKey) => (
                  <button
                    key={cityKey}
                    type="button"
                    onClick={() => setSelectedCity(cityKey)}
                    className={`px-3 py-2 text-xs font-bold rounded-lg border transition-all text-left truncate cursor-pointer ${
                      selectedCity === cityKey
                        ? 'bg-[#0B2A63] text-white border-[#0B2A63] shadow-xs'
                        : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
                    }`}
                  >
                    {cityLabels[cityKey].label}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* 2-Column Guide Display (Instructions + Amazon/Checkout Simulator) */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          
          {/* Left: Step-by-Step Explanation Cards */}
          <div className="lg:col-span-7 space-y-3.5">
            {addressFields.map((field, idx) => (
              <div 
                key={field.key}
                className="bg-white rounded-xl p-4 sm:p-5 border border-slate-200/90 shadow-2xs hover:border-[#0B2A63]/40 transition-colors flex flex-col sm:flex-row sm:items-center justify-between gap-4"
              >
                <div className="flex items-start gap-3.5">
                  <div className="w-8 h-8 rounded-full bg-[#0B2A63]/10 text-[#0B2A63] font-black text-sm flex items-center justify-center shrink-0 mt-0.5">
                    {idx + 1}
                  </div>
                  <div>
                    <h4 className="text-sm font-bold text-[#0B2A63]">{field.label}</h4>
                    <p className="text-xs text-slate-500 mt-0.5">{field.instruction}</p>
                    <div className="mt-2 inline-block px-3 py-1.5 bg-slate-50 border border-slate-200 rounded-md font-mono text-xs sm:text-sm font-semibold text-slate-900 select-all">
                      {field.value}
                    </div>
                  </div>
                </div>

                <button
                  type="button"
                  onClick={() => handleCopy(field.key, field.value)}
                  className={`self-end sm:self-center inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all shrink-0 cursor-pointer ${
                    copiedKey === field.key
                      ? 'bg-emerald-100 text-emerald-800 border border-emerald-300'
                      : 'bg-slate-100 hover:bg-[#FAB71A] hover:text-[#0B2A63] text-slate-700 border border-slate-200'
                  }`}
                  title="Copier ce champ"
                >
                  {copiedKey === field.key ? (
                    <>
                      <Check size={13} />
                      <span>{t('guide.copied_field')}</span>
                    </>
                  ) : (
                    <>
                      <Copy size={13} />
                      <span>{t('guide.copy_field')}</span>
                    </>
                  )}
                </button>
              </div>
            ))}
          </div>

          {/* Right: Checkout UI Simulator (Mirroring the Official Poster) */}
          <div className="lg:col-span-5 sticky top-24">
            <div className="bg-[#0B2A63] text-white rounded-2xl p-6 sm:p-7 shadow-xl border border-slate-800">
              <div className="flex items-center justify-between border-b border-white/15 pb-4 mb-5">
                <div className="flex items-center gap-2.5">
                  <div className="w-9 h-9 rounded-lg bg-[#FAB71A] text-[#0B2A63] flex items-center justify-center font-bold">
                    🛒
                  </div>
                  <div>
                    <span className="text-xs uppercase tracking-wider text-white/70 font-semibold block">Checkout Simulator</span>
                    <h3 className="text-base font-bold text-white">{t('guide.mock_title')}</h3>
                  </div>
                </div>
                <span className="text-[11px] font-mono px-2 py-0.5 rounded bg-white/10 text-[#FAB71A]">
                  USA Hub
                </span>
              </div>

              {/* Mock Checkout Form Fields */}
              <div className="space-y-3 text-xs">
                <div>
                  <span className="block text-white/60 mb-1 text-[11px]">Company Name :</span>
                  <div className="bg-white text-slate-900 font-semibold px-3 py-2 rounded-lg border border-white/20 font-mono text-xs">
                    GSV Business solutions
                  </div>
                </div>

                <div>
                  <span className="block text-white/60 mb-1 text-[11px]">First Name :</span>
                  <div className="bg-white text-slate-900 font-semibold px-3 py-2 rounded-lg border border-white/20 font-mono text-xs">
                    {recipientName || (lang === 'FR' ? 'Nom et prénom du destinataire' : 'Recipient full name')}
                  </div>
                </div>

                <div>
                  <span className="block text-white/60 mb-1 text-[11px]">Street Address :</span>
                  <div className="bg-white text-slate-900 font-semibold px-3 py-2 rounded-lg border border-white/20 font-mono text-xs">
                    3479 Holmead place NW
                  </div>
                </div>

                <div>
                  <span className="block text-[#FAB71A] font-semibold mb-1 text-[11px] flex items-center gap-1">
                    <Info size={12} /> Apt, Suite, Unit (Crucial) :
                  </span>
                  <div className="bg-[#FFFBEB] text-[#92400E] font-bold px-3 py-2 rounded-lg border border-[#FDE68A] font-mono text-xs">
                    {addressLine2}
                  </div>
                  <span className="text-[10px] text-white/60 block mt-1">
                    {lang === 'FR' ? 'Permet d\'identifier instantanément votre colis à son arrivée à Washington.' : 'Allows instant identification of your parcel upon arrival in Washington DC.'}
                  </span>
                </div>

                <div className="grid grid-cols-2 gap-2">
                  <div>
                    <span className="block text-white/60 mb-1 text-[11px]">City / ZIP :</span>
                    <div className="bg-white text-slate-900 font-semibold px-3 py-2 rounded-lg border border-white/20 font-mono text-xs truncate">
                      20010 - Washington DC
                    </div>
                  </div>
                  <div>
                    <span className="block text-white/60 mb-1 text-[11px]">State / Region :</span>
                    <div className="bg-white text-slate-900 font-semibold px-3 py-2 rounded-lg border border-white/20 font-mono text-xs">
                      DC (District of Columbia)
                    </div>
                  </div>
                </div>

                <div>
                  <span className="block text-white/60 mb-1 text-[11px]">Contact Phone :</span>
                  <div className="bg-white text-slate-900 font-semibold px-3 py-2 rounded-lg border border-white/20 font-mono text-xs">
                    +1 (202) 528-5958
                  </div>
                </div>
              </div>

              {/* Crucial Banner */}
              <div className="mt-6 p-4 rounded-xl bg-white/10 border border-white/20">
                <div className="flex items-start gap-3">
                  <div className="w-7 h-7 rounded-full bg-[#FAB71A] text-[#0B2A63] flex items-center justify-center shrink-0 font-bold text-sm">
                    💡
                  </div>
                  <p className="text-xs text-white/90 leading-relaxed">
                    {t('guide.mock_notice')}
                  </p>
                </div>
              </div>

              {/* Action Buttons */}
              <div className="mt-5 flex flex-col sm:flex-row gap-2.5">
                <button
                  type="button"
                  onClick={onOpenNotifyModal}
                  className="w-full py-3 px-4 rounded-xl bg-[#FAB71A] hover:bg-[#f5aa0c] text-[#0B2A63] font-bold text-xs uppercase tracking-wider text-center transition-all flex items-center justify-center gap-2 cursor-pointer shadow-md"
                >
                  <Package size={15} />
                  <span>{t('guide.btn_notify')}</span>
                </button>
                <a
                  href="https://wa.me/12025285958?text=Hello%20GSV%2C%20I%20would%20like%20assistance%20with%20addressing%20my%20package."
                  target="_blank"
                  rel="noopener noreferrer"
                  className="w-full sm:w-auto py-3 px-4 rounded-xl bg-white/15 hover:bg-white/25 text-white font-bold text-xs text-center transition-colors flex items-center justify-center gap-1.5"
                >
                  <MessageSquare size={14} className="text-[#25D366]" />
                  <span>{t('guide.btn_whatsapp')}</span>
                </a>
              </div>
            </div>
          </div>

        </div>

      </div>
    </section>
  );
};
