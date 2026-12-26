import React, { useState } from 'react';
import { X, Send, CheckCircle2, MessageSquare } from 'lucide-react';
import { motion } from 'motion/react';
import { useLanguage } from '../context/LanguageContext';

interface QuoteModalProps {
  isOpen: boolean;
  onClose: () => void;
  initialPlan?: string;
  initialPrice?: string;
}

export const QuoteModal: React.FC<QuoteModalProps> = ({ 
  isOpen, 
  onClose, 
  initialPlan, 
  initialPrice 
}) => {
  const { lang } = useLanguage();
  const [formData, setFormData] = useState({
    fullName: '',
    phone: '',
    email: '',
    service: initialPlan || 'Fret Aérien Express',
    destination: 'Douala',
    weight: '5 kg',
    notes: '',
  });
  const [submitted, setSubmitted] = useState(false);

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitted(true);
    window.open(`https://wa.me/12025285958?text=${whatsappMessage}`, '_blank', 'noopener');
  };

  const whatsappMessage = encodeURIComponent(
    (lang === 'FR' ? `Bonjour GSV, je voudrais réserver un envoi.` : `Hello GSV, I would like to book a shipment.`) + '\n' +
    `• ${lang === 'FR' ? 'Service' : 'Service'} : ${formData.service}\n` +
    `• ${lang === 'FR' ? 'Nom' : 'Name'} : ${formData.fullName}\n` +
    `• ${lang === 'FR' ? 'Téléphone' : 'Phone'} : ${formData.phone}\n` +
    `• ${lang === 'FR' ? 'Ville' : 'City'} : ${formData.destination}\n` +
    `• ${lang === 'FR' ? 'Poids estimé' : 'Estimated weight'} : ${formData.weight}\n` +
    `• ${lang === 'FR' ? 'Détails' : 'Details'} : ${formData.notes || '-'}`
  );

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
      {/* Backdrop */}
      <div 
        className="fixed inset-0 bg-slate-900/70 backdrop-blur-xs transition-opacity"
        onClick={onClose}
      />

      {/* Modal Dialog */}
      <motion.div 
        initial={{ opacity: 0, scale: 0.96, y: 15 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        exit={{ opacity: 0, scale: 0.96, y: 15 }}
        className="relative w-full max-w-lg bg-white rounded-3xl p-6 sm:p-8 shadow-2xl z-10 text-slate-800 max-h-[90vh] overflow-y-auto"
      >
        {/* Close Button */}
        <button
          onClick={onClose}
          className="absolute top-5 right-5 w-9 h-9 rounded-full bg-slate-100 hover:bg-[#FAB71A] flex items-center justify-center transition-colors cursor-pointer"
        >
          <X size={18} />
        </button>

        {submitted ? (
          <div className="text-center py-6 space-y-4">
            <div className="w-16 h-16 rounded-full bg-emerald-100 text-emerald-600 flex items-center justify-center mx-auto">
              <CheckCircle2 size={34} />
            </div>
            <h3 className="text-xl font-bold text-[#0B2A63]">
              {lang === 'FR' ? 'Votre demande est prête' : 'Your request is ready'}
            </h3>
            <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
              {lang === 'FR' 
                ? `WhatsApp s’ouvre avec votre demande : ${formData.service} vers ${formData.destination}. Appuyez sur Envoyer pour que GSV la reçoive.`
                : `WhatsApp opens with your request: ${formData.service} to ${formData.destination}. Press Send so that GSV receives it.`}
            </p>
            <div className="pt-2 flex flex-col sm:flex-row gap-3 justify-center">
              <a
                href={`https://wa.me/12025285958?text=${whatsappMessage}`}
                target="_blank"
                rel="noopener noreferrer"
                className="px-5 py-2.5 rounded-xl bg-[#25D366] text-white font-bold text-xs uppercase tracking-wider inline-flex items-center justify-center gap-2"
              >
                <MessageSquare size={16} />
                <span>{lang === 'FR' ? 'Ouvrir WhatsApp' : 'Open WhatsApp'}</span>
              </a>
              <button
                onClick={onClose}
                className="px-5 py-2.5 rounded-xl bg-slate-100 text-slate-700 font-bold text-xs uppercase tracking-wider"
              >
                {lang === 'FR' ? 'Fermer' : 'Close'}
              </button>
            </div>
          </div>
        ) : (
          <div>
            <div className="mb-6">
              <div className="inline-flex items-center gap-2 mb-1.5">
                <span className="w-2 h-2 rounded-full bg-[#FAB71A]" />
                <span className="text-[10px] font-bold uppercase tracking-widest text-[#0B2A63]">
                  GSV Business Solutions · Hub Washington DC
                </span>
              </div>
              <h3 className="text-2xl font-black text-[#0B2A63]">
                {initialPlan 
                  ? (lang === 'FR' ? `Réserver : ${initialPlan}` : `Book: ${initialPlan}`)
                  : (lang === 'FR' ? 'Demande de Cotation Express' : 'Instant Freight Quote')}
              </h3>
              {initialPrice && (
                <p className="text-xs text-slate-500 font-medium mt-1">
                  {lang === 'FR' ? 'Tarif indicatif :' : 'Estimated rate:'} <span className="text-[#0B2A63] font-bold font-mono">{initialPrice}</span>
                </p>
              )}
            </div>

            <form onSubmit={handleSubmit} className="space-y-3.5">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                    {lang === 'FR' ? 'Nom complet *' : 'Full Name *'}
                  </label>
                  <input
                    type="text"
                    required
                    placeholder="Ex : Alain Fotso"
                    value={formData.fullName}
                    onChange={(e) => setFormData({ ...formData, fullName: e.target.value })}
                    className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                  />
                </div>
                <div>
                  <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                    {lang === 'FR' ? 'Téléphone WhatsApp *' : 'Phone / WhatsApp *'}
                  </label>
                  <input
                    type="tel"
                    required
                    placeholder="+237 6XX XX XX XX"
                    value={formData.phone}
                    onChange={(e) => setFormData({ ...formData, phone: e.target.value })}
                    className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                  />
                </div>
              </div>

              <div>
                <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                  {lang === 'FR' ? 'Adresse Email' : 'Email Address'}
                </label>
                <input
                  type="email"
                  placeholder="your@email.com"
                  value={formData.email}
                  onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                />
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                    {lang === 'FR' ? 'Service' : 'Service Type'}
                  </label>
                  <select
                    value={formData.service}
                    onChange={(e) => setFormData({ ...formData, service: e.target.value })}
                    className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                  >
                    <option value="Fret Aérien Standard (15 $/kg)">{lang === 'FR' ? 'Fret Aérien Standard (15 $/kg)' : 'Standard Air Cargo (15 $/kg)'}</option>
                    <option value="Fret Aérien High-Tech (18 $/kg)">{lang === 'FR' ? 'Fret Aérien High-Tech (18 $/kg)' : 'High-Tech Air Cargo (18 $/kg)'}</option>
                    <option value="Stockage & Consolidation gratuite">{lang === 'FR' ? 'Stockage & Consolidation gratuite' : 'Free Storage & Consolidation'}</option>
                    <option value="Achats Assistés USA">{lang === 'FR' ? 'Achats Assistés USA' : 'Assisted Purchases USA'}</option>
                  </select>
                </div>
                <div>
                  <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                    {lang === 'FR' ? 'Ville de Destination' : 'Destination City'}
                  </label>
                  <select
                    value={formData.destination}
                    onChange={(e) => setFormData({ ...formData, destination: e.target.value })}
                    className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                  >
                    <option value="Douala">Douala (Branch / Delivery)</option>
                    <option value="Yaoundé">Yaoundé (Branch / Delivery)</option>
                    <option value="Bafoussam">Bafoussam</option>
                    <option value="Kribi">Kribi</option>
                    <option value="Autre région">{lang === 'FR' ? 'Autre région' : 'Other region'}</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                  {lang === 'FR' ? 'Poids estimé ou Nature du colis' : 'Estimated Weight or Contents'}
                </label>
                <input
                  type="text"
                  placeholder="Ex: 6 kg (clothes), 1 laptop..."
                  value={formData.weight}
                  onChange={(e) => setFormData({ ...formData, weight: e.target.value })}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                />
              </div>

              <div>
                <label className="text-[11px] font-bold uppercase text-slate-600 block mb-1">
                  {lang === 'FR' ? 'Commentaires / Liens web' : 'Notes / Online item links'}
                </label>
                <textarea
                  rows={2}
                  placeholder={lang === 'FR' ? 'Liens d\'articles ou questions particulières...' : 'Item links or special instructions...'}
                  value={formData.notes}
                  onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 focus:outline-none focus:border-[#0B2A63]"
                />
              </div>

              <button
                type="submit"
                className="w-full py-3.5 rounded-xl bg-[#0B2A63] text-white font-bold text-xs uppercase tracking-wider flex items-center justify-center gap-2 hover:bg-[#15459E] transition-colors shadow-md cursor-pointer"
              >
                <span>{lang === 'FR' ? 'Envoyer ma demande' : 'Submit my request'}</span>
                <Send size={15} />
              </button>
            </form>
          </div>
        )}
      </motion.div>
    </div>
  );
};
