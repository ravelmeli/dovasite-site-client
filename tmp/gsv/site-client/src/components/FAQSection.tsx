import React, { useState } from 'react';
import { ChevronDown, HelpCircle } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const FAQSection: React.FC = () => {
  const { t, lang } = useLanguage();
  const [openIndex, setOpenIndex] = useState<number | null>(0);

  const faqs = [
    {
      q: lang === 'FR' 
        ? 'Comment faire pour envoyer un colis à votre adresse aux USA ?'
        : 'How do I ship a package to your US address?',
      a: lang === 'FR'
        ? 'C\'est très simple ! Consultez notre Guide d\'Adresse ci-dessus. Lorsque vous commandez sur Amazon, eBay, Walmart ou tout autre site américain, indiquez "GSV Business solutions" comme Nom de société, votre Nom et Prénom, puis l\'adresse 3479 Holmead place NW, Washington DC 20010. Dans le complément d\'adresse, indiquez votre numéro camerounais et votre ville (ex: +237 699123456 DLA). Dès que vous avez le numéro de tracking US, notifiez-nous !'
        : 'It is very simple! Review our Address Guide above. When ordering on Amazon, eBay, Walmart, or any US retailer, enter "GSV Business solutions" as Company Name, your Full Name, and 3479 Holmead place NW, Washington DC 20010. In the address line 2 (apt/suite), enter your Cameroon phone number and city code (e.g. +237 699123456 DLA). Once you receive your US carrier tracking number, notify us!',
    },
    {
      q: lang === 'FR'
        ? 'Quels sont les délais de livraison entre Washington DC et le Cameroun ?'
        : 'What are the delivery transit times between Washington DC and Cameroon?',
      a: lang === 'FR'
        ? 'Pour le fret aérien express, le délai moyen est de 5 à 7 jours ouvrés après le décollage du vol cargo hebdomadaire vers Douala ou Yaoundé.'
        : 'For express air cargo, average transit is 5 to 7 business days following the weekly scheduled cargo flight to Douala or Yaounde.',
    },
    {
      q: lang === 'FR'
        ? 'Le dédouanement est-il compris dans vos tarifs ?'
        : 'Is customs clearance included in your rates?',
      a: lang === 'FR'
        ? 'Oui, tous nos tarifs aériens (15 $/kg standard, 18 $/kg high-tech) incluent le dédouanement standard par nos transitaires à Douala et Yaoundé. Vous n\'avez aucune démarche administrative complexe à faire à l\'aéroport.'
        : 'Yes, all air cargo rates ($15/kg standard, $18/kg high-tech) include standard customs brokerage by our licensed forwarders in Douala and Yaounde. You face zero bureaucratic hassle at the airport.',
    },
    {
      q: lang === 'FR'
        ? 'Comment fonctionne le service d\'Achats Assistés ?'
        : 'How does the Assisted Purchases / Personal Shopper service work?',
      a: lang === 'FR'
        ? 'Si vous n\'avez pas de carte bancaire américaine acceptée sur les sites US, vous nous envoyez les liens exacts des articles souhaités (Amazon, Apple Store, etc.). Nous calculons le montant en FCFA avec notre commission transparente (7%). Vous réglez au Cameroun par virement bancaire ou dépôt, et notre équipe effectue l\'achat avec nos comptes vérifiés aux États-Unis.'
        : 'If you lack a US payment card, send us the exact product links (Amazon, Apple Store, Walmart, etc.). We calculate the total in FCFA with our transparent 7% commission. You settle in Cameroon via local bank transfer or cash deposit, and our US team executes the checkout with verified accounts.',
    },
    {
      q: lang === 'FR'
        ? 'Puis-je regrouper plusieurs commandes passées sur différents sites ?'
        : 'Can I consolidate multiple orders from different US retailers?',
      a: lang === 'FR'
        ? 'Absolument ! Nous offrons jusqu\'à 30 jours de stockage gratuit à notre entrepôt de Washington DC. Vous pouvez commander sur plusieurs boutiques différentes ; une fois tous vos paquets arrivés, nous les consolidons dans un seul carton optimisé pour réduire au maximum vos frais de transport.'
        : 'Absolutely! We provide up to 30 days of free warehouse storage in Washington DC. You can shop from several different merchants; once all your parcels arrive, we consolidate them into a single volume-optimized carton to save you up to 40% on shipping fees.',
    },
    {
      q: lang === 'FR'
        ? 'Où et comment puis-je retirer mon colis à Douala ou Yaoundé ?'
        : 'Where and how do I collect my parcel in Douala or Yaounde?',
      a: lang === 'FR'
        ? 'Dès que le colis est dédouané, vous recevez un SMS et un message WhatsApp. Vous pouvez venir le retirer dans nos agences (Bonapriso/Akwa à Douala, Bastos à Yaoundé) ou demander une livraison directe à votre domicile ou bureau partout au Cameroun.'
        : 'As soon as customs clearance is completed, you receive instant SMS and WhatsApp notifications. You can collect your package at our regional branches (Bonapriso/Akwa in Douala, Bastos in Yaounde) or request direct home / office van delivery across Cameroon.',
    },
  ];

  const toggle = (idx: number) => {
    setOpenIndex(openIndex === idx ? null : idx);
  };

  return (
    <section className="py-24 bg-slate-50 border-b border-slate-200">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div className="text-center mb-14">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#0B2A63]/5 text-[#0B2A63] text-xs font-bold tracking-wide uppercase mb-3">
            <HelpCircle size={14} className="text-[#FAB71A]" />
            <span>{t('faq.badge')}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-[#0B2A63] tracking-tight">
            {t('faq.title')}
          </h2>
          <p className="mt-3 text-sm sm:text-base text-slate-600">
            {t('faq.desc')}
          </p>
        </div>

        <div className="space-y-3.5">
          {faqs.map((faq, idx) => {
            const isOpen = openIndex === idx;
            return (
              <div
                key={idx}
                className="bg-white rounded-xl border border-slate-200 shadow-2xs overflow-hidden transition-colors"
              >
                <button
                  type="button"
                  onClick={() => toggle(idx)}
                  className="w-full px-5 sm:px-6 py-4.5 text-left flex items-center justify-between gap-4 cursor-pointer focus:outline-none"
                >
                  <span className="text-sm sm:text-base font-bold text-[#0B2A63]">
                    {faq.q}
                  </span>
                  <ChevronDown
                    size={18}
                    className={`shrink-0 text-slate-400 transition-transform duration-200 ${
                      isOpen ? 'rotate-180 text-[#FAB71A]' : ''
                    }`}
                  />
                </button>

                {isOpen && (
                  <div className="px-5 sm:px-6 pb-5 pt-1 text-xs sm:text-sm text-slate-600 leading-relaxed border-t border-slate-100 bg-slate-50/50">
                    {faq.a}
                  </div>
                )}
              </div>
            );
          })}
        </div>

      </div>
    </section>
  );
};
