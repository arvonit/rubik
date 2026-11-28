import Footer from '@/components/Footer';
import Header from '@/components/Header';
import Solver from '@/components/Solver';

// Structured data that tells search engines this page is a free web app
const jsonLd = {
  '@context': 'https://schema.org',
  '@type': 'WebApplication',
  name: "Rubik's Cube Solver",
  url: 'https://rubik.arvind.me',
  description:
    "Online Rubik's Cube solver. Enter your cube's colors and get the moves to solve it.",
  applicationCategory: 'UtilitiesApplication',
  operatingSystem: 'Any',
  offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
  author: {
    '@type': 'Person',
    name: 'Arvind Kasiliya',
    url: 'https://arvind.me',
    sameAs: ['https://github.com/arvonit']
  },
  sameAs: 'https://github.com/arvonit/rubik'
};

export default function Home() {
  return (
    // Container
    <main className="mx-auto flex max-w-5xl flex-col items-center gap-6 px-4 py-10">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c') }}
      />
      <Header />
      <Solver />
      <Footer />
    </main>
  );
}
