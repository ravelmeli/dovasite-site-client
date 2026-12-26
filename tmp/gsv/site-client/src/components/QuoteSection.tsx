import React, { useState } from 'react';
import { Send, CheckCircle2, MessageSquare, Phone, Mail, MapPin } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { heroAirCargo } from '../assets/images';

export const QuoteSection: React.FC = () => {
  const { t, lang } = useLanguage();
  const [formData, setFormData] = useState({
    fullName: '',
    phone: '',
    email: '',
    serviceType: 'Fret Aérien Express',
    originState: 'Washington DC (Dépôt direct)',
    destinationCity: 'Douala',
    weightEstimate: '5 kg',
    message: '',
  });

  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitted(true);
    window.open(`https://wa.me/12025285958?text=${whatsappMessage}`, '_blank', 'noopener');
  };

  const whatsappMessage = encodeURIComponent(
    (lang === 'FR' ? `Bonjour GSV, je voudrais un devis.` : `Hello GSV, I would like a quote.`) + '\n' +
    `• ${lang === 'FR' ? 'Nom' : 'Name'} : ${formData.fullName}\n` +
    `• ${lang === 'FR' ? 'Téléphone' : 'Phone'} : ${formData.phone}\n` +
    `• ${lang === 'FR' ? 'E-mail' : 'Email'} : ${formData.email || '-'}\n` +
    `• ${lang === 'FR' ? 'Service' : 'Service'} : ${formData.serviceType}\n` +
    `• ${lang === 'FR' ? 'Ville' : 'City'} : ${formData.destinationCity}\n` +
    `• ${lang === 'FR' ? 'Poids ou nombre de colis' : 'Weight or parcels'} : ${formData.weightEstimate}\n` +
    `• ${lang === 'FR' ? 'Détails' : 'Details'} : ${formData.message || '-'}`
  );

  return (
    <section id="contact" className="py-24 bg-[#0B2A63] relative overflow-hidden text-white">
      {/* Background Decor */}
      <div className="absolute inset-0 z-0 opacity-15">
        <img
          src={heroAirCargo}
          alt="Logistics background"
          className="w-full h-full object-cover object-center"
          referrerPolicy="no-referrer"
        />
        <div className="absolute inset-0 bg-[#0B2A63]/90" />
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-start">
          
          {/* Left Column: Contact details & Washington Hub */}
          <div className="lg:col-span-5">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/10 text-[#FAB71A] text-xs font-bold tracking-wider uppercase mb-4">
              <span>{t('contact.badge')}</span>
            </div>

            <h2 className="text-3xl sm:text-4xl font-extrabold text-white leading-tight mb-6">
              {t('contact.title')}
            </h2>

            <p className="text-slate-200 text-sm leading-relaxed mb-8">
              {t('contact.desc')}
            </p>

            {/* Hub info card */}
            <div className="bg-white/10 backdrop-blur-md rounded-2xl p-6 border border-white/15 space-y-4">
              <div className="flex items-start gap-3">
                <MapPin size={20} className="text-[#FAB71A] shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-white">{t('contact.hub_title')}</h4>
                  <p className="text-xs text-slate-300 font-mono mt-0.5">
                    3479 Holmead place NW, Washington DC 20010
                  </p>
                  <p className="text-[11px] text-white/60 mt-0.5">
                    District of Columbia, United States
                  </p>
                </div>
              </div>

              <div className="flex items-start gap-3 pt-3 border-t border-white/10">
                <Phone size={18} className="text-[#FAB71A] shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-white">{t('contact.phone_title')}</h4>
                  <a
                    href="tel:+12025285958"
                    className="text-xs text-slate-200 hover:text-[#FAB71A] font-mono transition-colors block"
                  >
                    +1 (202) 528-5958
                  </a>
                </div>
              </div>

              <div className="flex items-start gap-3 pt-3 border-t border-white/10">
                <Mail size={18} className="text-[#FAB71A] shrink-0 mt-0.5" />
                <div>
                  <h4 className="text-sm font-bold text-white">{t('contact.email_title')}</h4>
                  <a
                    href="mailto:hello@gsvbs.com"
                    className="text-xs text-slate-200 hover:text-[#FAB71A] font-mono transition-colors block"
                  >
                    hello@gsvbs.com
                  </a>
                </div>
              </div>
            </div>

            {/* Direct WhatsApp banner */}
            <div className="mt-6 p-4 rounded-xl bg-[#25D366]/20 border border-[#25D366]/30 flex items-center justify-between gap-3">
              <div className="flex items-center gap-2.5">
                <MessageSquare size={20} className="text-[#25D366]" />
                <span className="text-xs font-bold text-white">{t('contact.wa_card_title')}</span>
              </div>
              <a
                href="https://wa.me/12025285958"
                target="_blank"
                rel="noopener noreferrer"
                className="px-3.5 py-1.5 rounded-lg bg-[#25D366] text-white font-black text-xs uppercase tracking-wider hover:bg-[#20ba59] transition-colors"
              >
                {t('contact.wa_card_btn')}
              </a>
            </div>
          </div>

          {/* Right Column: Quote / Contact Form */}
          <div className="lg:col-span-7">
            <div className="bg-white text-slate-800 rounded-3xl p-7 sm:p-10 shadow-2xl">
              <h3 className="text-2xl font-bold text-[#0B2A63] mb-1">
                {t('contact.form_title')}
              </h3>
              <p className="text-xs text-slate-500 mb-6">
                {t('contact.form_sub')}
              </p>

              {submitted ? (
                <div className="p-8 text-center bg-slate-50 rounded-2xl border border-emerald-200 space-y-4">
                  <div className="w-16 h-16 rounded-full bg-emerald-100 text-emerald-600 flex items-center justify-center mx-auto">
                    <CheckCircle2 size={32} />
                  </div>
                  <h4 className="text-xl font-bold text-slate-900">
                    {t('contact.success_title')}
                  </h4>
                  <p className="text-xs sm:text-sm text-slate-600">
                    {lang === 'FR' 
                      ? `Merci ${formData.fullName}. WhatsApp s’ouvre avec votre demande. Appuyez sur Envoyer pour que GSV la reçoive.`
                      : `Thank you ${formData.fullName}. WhatsApp opens with your request. Press Send so that GSV receives it.`}
                  </p>
                  <div className="pt-2 flex flex-col sm:flex-row gap-3 justify-center">
                    <a
                      href={`https://wa.me/12025285958?text=${whatsappMessage}`}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="px-5 py-2.5 rounded-xl bg-[#25D366] text-white font-bold text-xs uppercase tracking-wider inline-flex items-center justify-center gap-2"
                    >
                      <MessageSquare size={16} />
                      <span>{t('contact.btn_wa_fast')}</span>
                    </a>
                    <button
                      type="button"
                      onClick={() => setSubmitted(false)}
                      className="px-5 py-2.5 rounded-xl bg-slate-200 text-slate-800 font-bold text-xs uppercase tracking-wider"
                    >
                      {t('contact.btn_new')}
                    </button>
                  </div>
                </div>
              ) : (
                <form onSubmit={handleSubmit} className="space-y-4">
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                        {t('contact.name')}
                      </label>
                      <input
                        type="text"
                        required
                        value={formData.fullName}
                        onChange={(e) => setFormData({ ...formData, fullName: e.target.value })}
                        placeholder="Ex: Alain Fotso"
                        className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                      />
                    </div>

                    <div>
                      <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                        {t('contact.phone')}
                      </label>
                      <input
                        type="tel"
                        required
                        value={formData.phone}
                        onChange={(e) => setFormData({ ...formData, phone: e.target.value })}
                        placeholder="+237 6XX XX XX XX / +1 (202)..."
                        className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                      />
                    </div>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                        {t('contact.email')}
                      </label>
                      <input
                        type="email"
                        value={formData.email}
                        onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                        placeholder="your@email.com"
                        className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                      />
                    </div>

                    <div>
                      <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                        {t('contact.service')}
                      </label>
                      <select
                        value={formData.serviceType}
                        onChange={(e) => setFormData({ ...formData, serviceType: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                      >
                        <option value="Fret Aérien Express">{lang === 'FR' ? 'Fret Aérien Express (5-7 j)' : 'Express Air Cargo (5-7 days)'}</option>
                        <option value="Fret Aérien High-Tech">{lang === 'FR' ? 'Fret Aérien High-Tech (18 $/kg)' : 'High-Tech Air Cargo (18 $/kg)'}</option>
                        <option value="Achats Assistés USA">{lang === 'FR' ? 'Achats Assistés (Amazon, Apple...)' : 'Assisted Purchases (Amazon, Apple...)'}</option>
                        <option value="Stockage & Consolidation">{lang === 'FR' ? 'Stockage & Consolidation gratuite' : 'Free Storage & Consolidation'}</option>
                      </select>
                    </div>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                        {t('contact.dest')}
                      </label>
                      <select
                        value={formData.destinationCity}
                        onChange={(e) => setFormData({ ...formData, destinationCity: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                      >
                        <option value="Douala">Douala (Bonapriso / Akwa)</option>
                        <option value="Yaoundé">Yaoundé (Bastos / Centre)</option>
                        <option value="Bafoussam">Bafoussam</option>
                        <option value="Kribi">Kribi</option>
                        <option value="Autre">{lang === 'FR' ? 'Autre région' : 'Other region'}</option>
                      </select>
                    </div>

                    <div>
                      <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                        {t('contact.weight')}
                      </label>
                      <input
                        type="text"
                        value={formData.weightEstimate}
                        onChange={(e) => setFormData({ ...formData, weightEstimate: e.target.value })}
                        placeholder={lang === 'FR' ? 'Ex: 8 kg, 1 ordinateur...' : 'Ex: 8 kg, 1 laptop...'}
                        className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                      />
                    </div>
                  </div>

                  <div>
                    <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                      {t('contact.msg')}
                    </label>
                    <textarea
                      rows={3}
                      value={formData.message}
                      onChange={(e) => setFormData({ ...formData, message: e.target.value })}
                      placeholder={lang === 'FR' ? 'Précisez la nature des articles ou collez les liens Amazon/eBay...' : 'Item description, URLs, or special requirements...'}
                      className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                    />
                  </div>

                  <button
                    type="submit"
                    className="w-full py-4 rounded-xl bg-[#FAB71A] hover:bg-[#f5aa0c] text-[#0B2A63] font-black text-sm uppercase tracking-wider flex items-center justify-center gap-2 transition-all shadow-md cursor-pointer"
                  >
                    <span>{t('contact.btn_submit')}</span>
                    <Send size={16} />
                  </button>
                </form>
              )}
            </div>
          </div>

        </div>
      </div>
    </section>
  );
};
