<?php

namespace App\Http\Controllers;

// use Illuminate\Http\Request;

class PageController extends Controller
{
    public function home()
    {
        $names = ['Joshua', 'Padilla', 'Mark', '<script>alert("Hello World")</script>'];
        return view('page.home', compact('names'));
    }

    public function about()
    {
        return view('page.about');
    }

    public function contact()
    {
        return view('page.contact');
    }
}
