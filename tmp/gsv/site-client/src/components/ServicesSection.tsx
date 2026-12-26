import React from 'react';
import { Plane, ShoppingBag, Layers, ArrowRight, Check, ShieldCheck } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import {
  heroAirCargo,
  warehouseHandling,
  deliveryCameroon,
} from '../assets/images';

interface ServicesSectionProps {
  onDiscoverClick: () => void;
  onOpenQuoteModal: (serviceName?: string) => void;
}

export const ServicesSection: React.FC<ServicesSectionProps> = ({ onDiscoverClick, onOpenQuoteModal }) => {
  const { t, lang } = useLanguage();

  const services = [
    {
      number: '01',
      icon: Plane,
      title: lang === 'FR' ? 'Fret Aérien Express Hebdomadaire' : 'Weekly Express Air Cargo',
      timing: lang === 'FR' ? '5 à 7 jours ouvrés' : '5 to 7 business days',
      description: lang === 'FR'
        ? 'Liaison aérienne rapide pour vos colis de valeur et urgents. Embarquement sur vols réguliers vers Douala (DLA) et Yaoundé (YDE) avec formalités douanières complètes.'
        : 'Fast air connection for valuable and urgent parcels. Scheduled freight flights to Douala (DLA) and Yaounde (YDE) with full customs clearance.',
      items: lang === 'FR'
        ? [
            'Idéal smartphones, ordinateurs portables & tablettes',
            'Vêtements de marque, parfums & compléments alimentaires',
            'Pesée officielle certifiée et scellés inviolables',
            'Dédouanement sécurisé par nos transitaires agréés',
          ]
        : [
            'Ideal for smartphones, laptops & tablets',
            'Brand clothing, fragrances & nutritional supplements',
            'Certified electronic weighing & tamper-evident seals',
            'Secure customs clearance by licensed brokers',
          ],
      image: heroAirCargo,
      badge: lang === 'FR' ? 'Plus Rapide' : 'Fastest',
    },
    {
      number: '02',
      icon: ShoppingBag,
      title: lang === 'FR' ? 'Achats Assistés & Personal Shopper' : 'Assisted Purchases & Personal Shopper',
      timing: lang === 'FR' ? 'Commande sous 24h' : 'Order placed within 24h',
      description: lang === 'FR'
        ? 'Vous n\'avez pas de carte bancaire américaine acceptée sur Amazon US, Apple Store, Walmart, eBay ou Ralph Lauren ? Donnez-nous les liens, nous effectuons le paiement et expédions.'
        : 'Do not have a US credit card for Amazon US, Apple Store, Walmart, eBay, or Ralph Lauren? Send us the links, we handle the purchase and shipping.',
      items: lang === 'FR'
        ? [
            'Paiement facile en FCFA (virement ou dépôt local)',
            'Aucun blocage de carte ou d\'adresse bancaire US',
            'Vérification de conformité des articles reçus',
            'Assistance pour dénicher les meilleures promotions US',
          ]
        : [
            'Easy local payment in FCFA (transfer or deposit)',
            'Zero US card or billing address rejection issues',
            'Inspection and verification of received merchandise',
            'Support to access special US sales & deals',
          ],
      image: warehouseHandling,
      badge: lang === 'FR' ? 'Clé en Main' : 'Turnkey',
    },
    {
      number: '03',
      icon: Layers,
      title: lang === 'FR' ? 'Stockage & Consolidation Gratuite' : 'Free Storage & Package Consolidation',
      timing: lang === 'FR' ? 'Jusqu\'à 30 jours gratuits' : 'Up to 30 days free',
      description: lang === 'FR'
        ? 'Achetez chez plusieurs marchands différents à votre rythme. Nous réceptionnons chacun de vos colis à Washington DC, les stockons gratuitement et les regroupons dans un seul carton.'
        : 'Shop from multiple merchants at your own pace. We receive each package in Washington DC, store them for free, and repack them into a single carton.',
      items: lang === 'FR'
        ? [
            'Jusqu\'à 40% d\'économie sur les frais de transport aérien',
            'Optimisation du poids volumétrique',
            'Photos de contrôle à la demande avant expédition',
            'Entrepôt sécurisé et surveillé 24h/24 à Washington DC',
          ]
        : [
            'Save up to 40% on air freight shipping costs',
            'Volumetric weight optimization and repacking',
            'Photo verification upon request before shipping',
            'Secure warehouse monitored 24/7 in Washington DC',
          ],
      image: deliveryCameroon,
      badge: lang === 'FR' ? 'Économie Maximale' : 'Max Savings',
    },
  ];

  return (
    <section id="services" className="py-24 bg-slate-50 border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Section Header */}
        <div className="max-w-3xl mx-auto text-center mb-16">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
            <ShieldCheck size={14} className="text-[#FAB71A]" />
            <span>{t('services.badge')}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight">
            {t('services.title')}
          </h2>
          <p className="mt-4 text-base sm:text-lg text-slate-600">
            {t('services.desc')}
          </p>
        </div>

        {/* 3 Bento Services Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {services.map((service, idx) => {
            const Icon = service.icon;
            return (
              <div
                key={idx}
                className="bg-white rounded-2xl overflow-hidden border border-slate-200 shadow-sm hover:shadow-md transition-shadow flex flex-col justify-between"
              >
                <div>
                  {/* Service Visual Thumbnail */}
                  <div className="relative h-48 sm:h-56 overflow-hidden bg-slate-100">
                    <img
                      src={service.image}
                      alt={service.title}
                      className="w-full h-full object-cover object-center transform hover:scale-105 transition-transform duration-500"
                      referrerPolicy="no-referrer"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                    
                    <div className="absolute top-4 left-4 flex items-center gap-2">
                      <span className="w-9 h-9 rounded-xl bg-[#0B2A63] text-white flex items-center justify-center font-mono font-black text-sm shadow-md">
                        {service.number}
                      </span>
                      <span className="px-3 py-1 rounded-full bg-[#FAB71A] text-[#0B2A63] font-black text-xs uppercase tracking-wider shadow-sm">
                        {service.badge}
                      </span>
                    </div>

                    <div className="absolute bottom-3 left-4 right-4 text-white">
                      <span className="text-xs font-semibold text-white/90">
                        {lang === 'FR' ? 'Délai moyen :' : 'Transit time:'} <strong className="text-[#FAB71A]">{service.timing}</strong>
                      </span>
                    </div>
                  </div>

                  {/* Body Content */}
                  <div className="p-6 sm:p-7">
                    <div className="flex items-center gap-3 mb-3">
                      <div className="w-10 h-10 rounded-xl bg-[#0B2A63]/10 text-[#0B2A63] flex items-center justify-center shrink-0">
                        <Icon size={20} />
                      </div>
                      <h3 className="text-xl font-bold text-[#0B2A63]">
                        {service.title}
                      </h3>
                    </div>

                    <p className="text-sm text-slate-600 mb-5 leading-relaxed">
                      {service.description}
                    </p>

                    <div className="space-y-2 border-t border-slate-100 pt-4">
                      {service.items.map((item, iIdx) => (
                        <div key={iIdx} className="flex items-start gap-2.5 text-xs text-slate-700">
                          <Check size={14} className="text-emerald-600 shrink-0 mt-0.5" />
                          <span>{item}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>

                {/* Footer Action */}
                <div className="px-6 py-4 bg-slate-50 border-t border-slate-100 flex items-center justify-between">
                  <a
                    href="#guide-adresse"
                    className="text-xs font-bold uppercase tracking-wider text-slate-600 hover:text-[#0B2A63] transition-colors"
                  >
                    {t('services.btn_address')}
                  </a>

                  <button
                    type="button"
                    onClick={() => onOpenQuoteModal(service.title)}
                    className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-[#0B2A63] text-white hover:bg-[#15459E] font-bold text-xs uppercase tracking-wider transition-colors cursor-pointer"
                  >
                    <span>{t('services.btn_quote')}</span>
                    <ArrowRight size={14} />
                  </button>
                </div>
              </div>
            );
          })}
        </div>

      </div>
    </section>
  );
};
