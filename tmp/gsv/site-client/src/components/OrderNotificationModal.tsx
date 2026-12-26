import React, { useState } from 'react';
import { X, Send, CheckCircle2, Package, AlertCircle, MessageSquare } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

interface OrderNotificationModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const OrderNotificationModal: React.FC<OrderNotificationModalProps> = ({ isOpen, onClose }) => {
  const { t, lang } = useLanguage();
  const [formData, setFormData] = useState({
    fullName: '',
    phone: '',
    email: '',
    city: 'Douala',
    carrier: 'Amazon',
    trackingNumber: '',
    itemDescription: '',
    estimatedValue: '',
    shippingMode: 'Aérien Express',
  });
  const [submitted, setSubmitted] = useState(false);
  const [generatedRef, setGeneratedRef] = useState('');

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const cityCode = formData.city === 'Yaoundé' ? 'YDE' : 'DLA';
    const randomDigits = Math.floor(10000 + Math.random() * 90000);
    const ref = `GSV-${cityCode}-${randomDigits}`;
    setGeneratedRef(ref);

    try {
      const stored = JSON.parse(localStorage.getItem('gsv_my_shipments') || '[]');
      stored.unshift({ ...formData, ref, date: new Date().toLocaleDateString('fr-FR') });
      localStorage.setItem('gsv_my_shipments', JSON.stringify(stored.slice(0, 10)));
    } catch {
      // ignore
    }

    setSubmitted(true);
  };

  const handleReset = () => {
    setSubmitted(false);
    onClose();
  };

  const whatsappMessage = encodeURIComponent(
    (lang === 'FR' ? `Bonjour GSV, un colis arrive chez vous à Washington DC.` : `Hello GSV, a parcel is on its way to you in Washington DC.`) + '\n' +
    `• ${lang === 'FR' ? 'Référence GSV' : 'GSV ref'} : ${generatedRef}\n` +
    `• ${lang === 'FR' ? 'Destinataire' : 'Recipient'} : ${formData.fullName}\n` +
    `• ${lang === 'FR' ? 'Téléphone' : 'Phone'} : +237 ${formData.phone}\n` +
    `• ${lang === 'FR' ? 'Ville' : 'City'} : ${formData.city}\n` +
    `• ${lang === 'FR' ? 'Transporteur' : 'Carrier'} : ${formData.carrier}\n` +
    `• ${lang === 'FR' ? 'Numéro de suivi' : 'Tracking number'} : ${formData.trackingNumber}\n` +
    `• ${lang === 'FR' ? 'Contenu' : 'Contents'} : ${formData.itemDescription}\n`
  );

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/70 backdrop-blur-xs animate-fadeIn">
      <div className="relative w-full max-w-xl bg-white rounded-2xl shadow-2xl border border-slate-200 overflow-hidden max-h-[90vh] flex flex-col">
        
        {/* Modal Header */}
        <div className="bg-[#0B2A63] text-white px-6 py-5 flex items-center justify-between shrink-0">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-[#FAB71A] text-[#0B2A63] flex items-center justify-center font-bold">
              <Package size={20} />
            </div>
            <div>
              <h3 className="text-base sm:text-lg font-bold">{t('modal.notify.title')}</h3>
              <p className="text-xs text-white/70">
                {t('modal.notify.subtitle')}
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="w-8 h-8 rounded-lg bg-white/10 hover:bg-white/20 text-white flex items-center justify-center transition-colors cursor-pointer"
          >
            <X size={18} />
          </button>
        </div>

        {/* Modal Body */}
        <div className="p-6 overflow-y-auto">
          {submitted ? (
            <div className="text-center py-4 space-y-4">
              <div className="w-16 h-16 rounded-full bg-emerald-100 text-emerald-600 flex items-center justify-center mx-auto">
                <CheckCircle2 size={36} />
              </div>
              <h4 className="text-xl font-bold text-slate-900">
                {t('modal.notify.success_title')}
              </h4>
              <p className="text-sm text-slate-600 max-w-md mx-auto">
                {t('modal.notify.ref_label')}
              </p>
              <div className="inline-block px-5 py-2.5 rounded-xl bg-[#0B2A63] text-[#FAB71A] font-mono text-xl font-black tracking-wider">
                {generatedRef}
              </div>
              <p className="text-xs text-slate-500 max-w-md mx-auto">
                {t('modal.notify.success_desc')}
              </p>

              {/* Direct WhatsApp Share */}
              <div className="pt-4 flex flex-col sm:flex-row gap-3 justify-center">
                <a
                  href={`https://wa.me/12025285958?text=${whatsappMessage}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-[#25D366] hover:bg-[#20ba59] text-white font-bold text-sm shadow-md transition-colors"
                >
                  <MessageSquare size={18} />
                  <span>{t('modal.notify.btn_wa_share')}</span>
                </a>
                <button
                  type="button"
                  onClick={handleReset}
                  className="px-5 py-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold text-sm transition-colors cursor-pointer"
                >
                  {t('modal.notify.btn_close')}
                </button>
              </div>
            </div>
          ) : (
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="bg-blue-50 border border-blue-200 rounded-xl p-3 text-xs text-[#0B2A63] flex items-start gap-2.5">
                <AlertCircle size={16} className="text-[#0B2A63] shrink-0 mt-0.5" />
                <span>
                  {t('modal.notify.banner')}
                </span>
              </div>

              {/* Contact Information */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t('modal.notify.name')}
                  </label>
                  <input
                    type="text"
                    required
                    value={formData.fullName}
                    onChange={(e) => setFormData({ ...formData, fullName: e.target.value })}
                    placeholder="Ex: Alain Fotso"
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                  />
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t('modal.notify.phone')}
                  </label>
                  <div className="flex">
                    <span className="px-2.5 py-2 bg-slate-100 border border-r-0 border-slate-300 text-slate-600 text-xs font-bold rounded-l-lg">
                      +237
                    </span>
                    <input
                      type="tel"
                      required
                      value={formData.phone}
                      onChange={(e) => setFormData({ ...formData, phone: e.target.value })}
                      placeholder="699 12 34 56"
                      className="w-full px-3 py-2 rounded-r-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                    />
                  </div>
                </div>
              </div>

              {/* Email & City */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t('modal.notify.email')}
                  </label>
                  <input
                    type="email"
                    value={formData.email}
                    onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                    placeholder="your@email.com"
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                  />
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t('modal.notify.city')}
                  </label>
                  <select
                    value={formData.city}
                    onChange={(e) => setFormData({ ...formData, city: e.target.value })}
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                  >
                    <option value="Douala">Douala (Bonapriso Branch)</option>
                    <option value="Yaoundé">Yaoundé (Bastos Branch)</option>
                    <option value="Bafoussam">Bafoussam</option>
                    <option value="Kribi">Kribi</option>
                    <option value="Garoua">Garoua</option>
                  </select>
                </div>
              </div>

              {/* Carrier & Tracking US */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t('modal.notify.carrier')}
                  </label>
                  <select
                    value={formData.carrier}
                    onChange={(e) => setFormData({ ...formData, carrier: e.target.value })}
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                  >
                    <option value="Amazon">Amazon Logistics (TBA...)</option>
                    <option value="UPS">UPS (1Z...)</option>
                    <option value="FedEx">FedEx Express / Ground</option>
                    <option value="USPS">USPS (Postal Service)</option>
                    <option value="DHL">DHL Express</option>
                    <option value="Other">Other Carrier</option>
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t('modal.notify.tracking')}
                  </label>
                  <input
                    type="text"
                    required
                    value={formData.trackingNumber}
                    onChange={(e) => setFormData({ ...formData, trackingNumber: e.target.value })}
                    placeholder="Ex: TBA304928194, 1Z999..."
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm font-mono focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                  />
                </div>
              </div>

              {/* Content Description */}
              <div>
                <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1">
                  {t('modal.notify.desc')}
                </label>
                <input
                  type="text"
                  required
                  value={formData.itemDescription}
                  onChange={(e) => setFormData({ ...formData, itemDescription: e.target.value })}
                  placeholder="Ex: 1 iPhone 16 Pro, 2 pairs of sneakers, clothing"
                  className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-[#0B2A63]"
                />
              </div>

              {/* Shipping mode */}
              <div className="pt-1">
                <div className="flex items-center justify-between p-2.5 rounded-lg border bg-[#0B2A63]/5 text-[#0B2A63] border-[#0B2A63]/20 text-xs font-bold">
                  <span>{lang === 'FR' ? 'Expédition par Fret Aérien Express' : 'Express Air Cargo Shipping'}</span>
                  <span className="text-[11px] font-semibold text-slate-600">{lang === 'FR' ? '5 à 7 jours ouvrés' : '5-7 business days'}</span>
                </div>
              </div>

              {/* Submit CTA */}
              <div className="pt-3">
                <button
                  type="submit"
                  className="w-full py-3.5 px-4 rounded-xl bg-[#FAB71A] hover:bg-[#f5aa0c] text-[#0B2A63] font-black text-sm uppercase tracking-wider flex items-center justify-center gap-2 shadow-md transition-all cursor-pointer"
                >
                  <Send size={16} />
                  <span>{t('modal.notify.btn_submit')}</span>
                </button>
              </div>
            </form>
          )}
        </div>

      </div>
    </div>
  );
};
