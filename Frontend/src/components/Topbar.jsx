export default function TopBar() {
  const email = sessionStorage.getItem("email") || "Signed-in user";
  const role = sessionStorage.getItem("role") || "user";
  const displayName = role.charAt(0).toUpperCase() + role.slice(1);
  const initial = email.charAt(0).toUpperCase();

  return (
    <header className="h-12 bg-white border-b border-slate-200 flex items-center justify-end px-6">
      <div className="flex items-center gap-3">
        <div className="text-right leading-tight">
          <p className="text-sm font-medium text-slate-800">{displayName}</p>
          <p className="text-[11px] text-slate-500">{email}</p>
        </div>
        <div className="w-9 h-9 rounded-full bg-blue-600 flex items-center justify-center text-white text-sm font-semibold">
          {initial}
        </div>
      </div>
    </header>
  );
}
