import Header from '@/components/Header';
import Solver from '@/components/Solver';

export default function Home() {
  return (
    <main /* Container */ className="mx-auto flex max-w-5xl flex-col items-center gap-6 px-4 py-10">
      <Header />
      <Solver />
    </main>
  );
}
