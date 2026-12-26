import { useState } from 'react';
import { LanguageProvider } from './context/LanguageContext';
import { Header } from './components/Header';
import { Hero } from './components/Hero';
import { FeatureCards } from './components/FeatureCards';
import { AddressGuideSection } from './components/AddressGuideSection';
import { AboutSection } from './components/AboutSection';
import { CountersSection } from './components/CountersSection';
import { ServicesSection } from './components/ServicesSection';
import { CalculatorSection } from './components/CalculatorSection';
import { TrackingSection } from './components/TrackingSection';
import { WhyChooseSection } from './components/WhyChooseSection';
import { PricingSection } from './components/PricingSection';
import { BrandsSection } from './components/BrandsSection';
import { MarqueeSection } from './components/MarqueeSection';
import { TestimonialsSection } from './components/TestimonialsSection';
import { FAQSection } from './components/FAQSection';
import { QuoteSection } from './components/QuoteSection';
import { FooterSection } from './components/FooterSection';
import { OffcanvasSidebar } from './components/OffcanvasSidebar';
import { QuoteModal } from './components/QuoteModal';
import { OrderNotificationModal } from './components/OrderNotificationModal';
import { WhatsAppFloatingButton } from './components/WhatsAppFloatingButton';

function MainLayout() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [quoteModalOpen, setQuoteModalOpen] = useState(false);
  const [notifyModalOpen, setNotifyModalOpen] = useState(false);
  const [selectedPlan, setSelectedPlan] = useState<{ name: string; price: string } | undefined>(undefined);

  const handleOpenQuoteModal = (planName?: string, price?: string) => {
    if (planName && price) {
      setSelectedPlan({ name: planName, price });
    } else {
      setSelectedPlan(undefined);
    }
    setQuoteModalOpen(true);
  };

  const handleBookFromCalculator = (details: {
    mode: string;
    weight: number;
    unit: string;
    city: string;
    totalUSD: number;
    totalXAF: number;
  }) => {
    setSelectedPlan({
      name: `${details.mode} (${details.weight} ${details.unit} -> ${details.city})`,
      price: `${details.totalUSD} $ (≈ ${details.totalXAF.toLocaleString()} FCFA)`,
    });
    setQuoteModalOpen(true);
  };

  const handleScrollToQuote = () => {
    const quoteEl = document.getElementById('contact');
    if (quoteEl) {
      quoteEl.scrollIntoView({ behavior: 'smooth' });
    } else {
      setQuoteModalOpen(true);
    }
  };

  return (
    <div className="min-h-screen bg-[#F8FAFC] text-[#334155] font-sans selection:bg-[#FAB71A] selection:text-[#0B2A63]">
      {/* Offcanvas Drawer for Hub & Contacts */}
      <OffcanvasSidebar 
        isOpen={sidebarOpen} 
        onClose={() => setSidebarOpen(false)} 
      />

      {/* Quote / Booking Modal */}
      {quoteModalOpen && <QuoteModal
        isOpen={quoteModalOpen}
        onClose={() => setQuoteModalOpen(false)}
        initialPlan={selectedPlan?.name}
        initialPrice={selectedPlan?.price}
      />}

      {/* Package Notification Modal */}
      <OrderNotificationModal
        isOpen={notifyModalOpen}
        onClose={() => setNotifyModalOpen(false)}
      />

      {/* WhatsApp Floating Chat */}
      <WhatsAppFloatingButton />

      {/* Header */}
      <Header 
        onOpenSidebar={() => setSidebarOpen(true)}
        onOpenNotifyModal={() => setNotifyModalOpen(true)}
        onOpenQuoteModal={() => handleOpenQuoteModal()}
      />

      {/* Main Content Flow */}
      <main>
        {/* 1. Hero Section */}
        <Hero 
          onDiscoverClick={handleScrollToQuote}
          onOpenNotifyModal={() => setNotifyModalOpen(true)}
        />

        {/* 2. Flagship Service Strips */}
        <FeatureCards />

        {/* 3. Detailed Address Guide & Interactive E-Commerce Simulator */}
        <AddressGuideSection 
          onOpenNotifyModal={() => setNotifyModalOpen(true)} 
        />

        {/* 4. About GSV Business Solutions */}
        <AboutSection onDiscoverClick={handleScrollToQuote} />

        {/* 5. Key Quantified Stats */}
        <CountersSection />

        {/* 6. Core Services Bento Showcase */}
        <ServicesSection 
          onDiscoverClick={handleScrollToQuote}
          onOpenQuoteModal={(name) => handleOpenQuoteModal(name, 'Sur devis')}
        />

        {/* 7. Instant Shipping Rate & Tariff Calculator (USD & FCFA) */}
        <CalculatorSection onBookShipping={handleBookFromCalculator} />

        {/* 8. Live Real-Time Parcel Tracking */}
        <TrackingSection />

        {/* 9. 4 Pillars / Why Choose Us */}
        <WhyChooseSection onDiscoverClick={handleScrollToQuote} />

        {/* 10. Pricing Plans */}
        <PricingSection onSelectPlan={(name, price) => handleOpenQuoteModal(name, price)} />

        {/* 11. Supported Online US Retailers */}
        <BrandsSection />

        {/* 12. Dual Moving Marquee */}
        <MarqueeSection />

        {/* 13. Customer Testimonials */}
        <TestimonialsSection />

        {/* 14. Shipping FAQ */}
        <FAQSection />

        {/* 15. Custom Quote & Contact */}
        <QuoteSection />
      </main>

      {/* 16. Footer */}
      <FooterSection />
    </div>
  );
}

export default function App() {
  return (
    <LanguageProvider>
      <MainLayout />
    </LanguageProvider>
  );
}
