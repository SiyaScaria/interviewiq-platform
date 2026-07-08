export default function HomePage() {
  return (
    <section className="flex flex-col items-center justify-center min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 p-8 fade-in">
      <h1 className="text-5xl font-bold text-indigo-600 mb-4 animate-pulse-slow">Welcome to InterviewIQ</h1>
      <p className="text-xl text-slate-200 mb-8 max-w-2xl text-center">
        Master your interviews with AI‑driven feedback, instant ATS scoring, and personalized learning roadmaps.
      </p>
      <a href="/login" className="px-6 py-3 bg-indigo-600 text-white rounded hover:bg-indigo-500 transition-colors shadow-lg">
        Get Started
      </a>
    </section>
  );
}
